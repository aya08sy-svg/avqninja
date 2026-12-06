#!/usr/bin/env python3
# AVQ-STACK v4 unstacker. Python 3.8+, stdlib only. Reads AVQ4_STACK_*_partNN.txt files as bytes, verifies every
# file's byte count and sha256, and writes the tree. Never executes anything.
#   python3 -I unstack_v2.py --dir <stackdir> list
#   python3 -I unstack_v2.py --dir <stackdir> verify
#   python3 -I unstack_v2.py --dir <stackdir> extract <DEST> [--force]
import argparse, hashlib, json, os, re, sys

BEGIN = re.compile(rb'^<<<<<@@([0-9a-f]{12})@@ FILE-BEGIN (\{.*\}) >>>>>\n$')

def parse(stackdir):
    files = []
    names = sorted(p for p in os.listdir(stackdir) if p.startswith('AVQ4_STACK_') and p.endswith('.txt'))
    if not names:
        sys.exit('no AVQ4_STACK_*.txt in ' + stackdir)
    for name in names:
        with open(os.path.join(stackdir, name), 'rb') as fh:
            data = fh.read()
        pos = 0
        while True:
            i = data.find(b'<<<<<@@', pos)
            if i < 0:
                break
            j = data.find(b'\n', i)
            m = BEGIN.match(data[i:j + 1])
            if not m:
                pos = j + 1
                continue
            token, meta = m.group(1).decode(), json.loads(m.group(2).decode('utf-8'))
            start = j + 1
            end = start + meta['bytes']
            content = data[start:end]
            tail = data[end:end + 200]
            exp_end = ('\n<<<<<@@%s@@ FILE-END %d >>>>>\n' % (token, meta['n'])).encode()
            ok_end = tail.startswith(exp_end)
            sha = hashlib.sha256(content).hexdigest()
            files.append({'part': name, 'n': meta['n'], 'stack': meta['stack'], 'path': meta['path'], 'bytes': meta['bytes'],
                          'sha_ok': sha == meta['sha256'], 'end_ok': ok_end, 'content': content, 'mtime': meta.get('mtime')})
            pos = end + len(exp_end)
    return files

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', required=True)
    ap.add_argument('cmd', choices=['list', 'verify', 'extract'])
    ap.add_argument('dest', nargs='?')
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()
    files = parse(a.dir)
    bad = [f for f in files if not (f['sha_ok'] and f['end_ok'])]
    if a.cmd == 'list':
        for f in files:
            print('%5d %-14s %9d %s' % (f['n'], f['stack'], f['bytes'], f['path']))
    print('files: %d  bytes: %d  bad: %d' % (len(files), sum(f['bytes'] for f in files), len(bad)))
    for f in bad[:20]:
        print('BAD', f['n'], f['path'], 'sha_ok=%s end_ok=%s' % (f['sha_ok'], f['end_ok']))
    if a.cmd == 'extract':
        if not a.dest:
            sys.exit('dest required')
        if bad and not a.force:
            sys.exit('RESULT: FAILED verify; not extracting')
        written = 0
        for f in files:
            if '..' in f['path'].split('/') or f['path'].startswith('/'):
                sys.exit('unsafe path ' + f['path'])
            out = os.path.join(a.dest, f['path'])
            os.makedirs(os.path.dirname(out), exist_ok=True)
            if os.path.exists(out) and not a.force:
                continue
            with open(out, 'wb') as o:
                o.write(f['content'])
            if f['mtime']:
                os.utime(out, (f['mtime'], f['mtime']))
            written += 1
        print('written:', written, 'to', a.dest)
    print('RESULT:', 'READY' if not bad else 'FAILED')
    sys.exit(0 if not bad else 1)

if __name__ == '__main__':
    main()
