#!/usr/bin/env python3
"""Unstack AVQ-P2 parts. Tolerant of anything a text pipeline does to them.

Markers are matched with \\s* on both ends and base64 payloads have ALL
whitespace stripped before decoding, so CRLF conversion, CR injection,
trailing-space trimming and re-wrapping cannot corrupt a payload. Every
file is checked against the sha256 recorded at stack time; a mismatch is
reported per file, never swallowed.

  python3 -I unstack_part2.py --dir <parts dir> verify
  python3 -I unstack_part2.py --dir <parts dir> extract <target>

There is no --force. If a part is damaged the right move is to fetch it
again, not to write 96% of a tree and call it an install.
"""
import argparse, base64, binascii, glob, hashlib, json, os, re, sys

MAGIC = 'AVQ-P2'
PART  = re.compile(r'^\s*<<<AVQ-P2 ([0-9a-f]{12}) PART (\d+)/(\d+) >>>\s*$')
BEGIN = re.compile(r'^\s*<<<AVQ-P2 ([0-9a-f]{12}) BEGIN (\{.*\}) >>>\s*$')
END   = re.compile(r'^\s*<<<AVQ-P2 ([0-9a-f]{12}) END (\d+) >>>\s*$')
PEND  = re.compile(r'^\s*<<<AVQ-P2 ([0-9a-f]{12}) PART-END (\d+) files=(\d+) >>>\s*$')
WS    = re.compile(rb'\s+')


def read_parts(d):
    names = sorted(glob.glob(os.path.join(d, '*_part*.txt')))
    if not names:
        sys.exit('E_NO_PARTS: no *_part*.txt under %s' % d)
    seen, token, declared = {}, None, None
    for nm in names:
        with open(nm, 'r', encoding='utf-8', errors='replace') as fh:
            first = fh.readline()
        m = PART.match(first)
        if not m:
            sys.exit('E_BAD_PART_HEADER: %s does not start with an %s PART line.\n'
                     '  got: %r' % (os.path.basename(nm), MAGIC, first[:120]))
        tok, idx, tot = m.group(1), int(m.group(2)), int(m.group(3))
        if token is None:
            token, declared = tok, tot
        elif tok != token:
            sys.exit('E_TOKEN_MISMATCH: %s carries token %s, expected %s. '
                     'Parts from two different builds are mixed.'
                     % (os.path.basename(nm), tok, token))
        if idx in seen:
            sys.exit('E_DUPLICATE_PART: part %d appears twice' % idx)
        seen[idx] = nm
    missing = [i for i in range(1, declared + 1) if i not in seen]
    if missing:
        sys.exit('E_MISSING_PARTS: %d of %d present; missing part(s) %s'
                 % (len(seen), declared, ', '.join(map(str, missing))))
    return token, [seen[i] for i in range(1, declared + 1)]


def parse(token, paths):
    files, errs = [], []
    for p in paths:
        meta, buf = None, []
        with open(p, 'r', encoding='utf-8', errors='replace') as fh:
            for ln, line in enumerate(fh, 1):
                if PART.match(line) or PEND.match(line):
                    continue
                m = BEGIN.match(line)
                if m:
                    if meta is not None:
                        errs.append('%s:%d BEGIN inside an open record (%s)'
                                    % (os.path.basename(p), ln, meta['path']))
                    try:
                        meta = json.loads(m.group(2))
                    except ValueError as e:
                        errs.append('%s:%d unreadable BEGIN meta: %s'
                                    % (os.path.basename(p), ln, e))
                        meta = None
                    buf = []
                    continue
                m = END.match(line)
                if m:
                    if meta is None:
                        errs.append('%s:%d END with no open record'
                                    % (os.path.basename(p), ln))
                        continue
                    if int(m.group(2)) != meta['n']:
                        errs.append('%s:%d END %s closes record %s'
                                    % (os.path.basename(p), ln, m.group(2), meta['n']))
                    payload = WS.sub(b'', b''.join(buf))
                    try:
                        raw = base64.b64decode(payload, validate=True)
                    except (binascii.Error, ValueError) as e:
                        errs.append('%s: base64 will not decode (%s)' % (meta['path'], e))
                        meta, buf = None, []
                        continue
                    files.append({'path': meta['path'], 'n': meta['n'],
                                  'sha_ok': hashlib.sha256(raw).hexdigest() == meta['sha256'],
                                  'size_ok': len(raw) == meta['bytes'],
                                  'content': raw})
                    meta, buf = None, []
                    continue
                if meta is not None:
                    buf.append(line.encode('utf-8', 'surrogateescape'))
        if meta is not None:
            errs.append('%s: record %s (%s) never closed - part truncated?'
                        % (os.path.basename(p), meta['n'], meta['path']))
    return files, errs


def report(files, errs, expect=None):
    bad = [f for f in files if not (f['sha_ok'] and f['size_ok'])]
    print('files: %d  bytes: %d  bad: %d  errors: %d'
          % (len(files), sum(len(f['content']) for f in files), len(bad), len(errs)))
    for e in errs[:40]:
        print('ERR ', e)
    for f in bad[:40]:
        print('BAD ', f['n'], f['path'], 'sha_ok=%s size_ok=%s' % (f['sha_ok'], f['size_ok']))
    if expect is not None and len(files) != expect:
        print('COUNT MISMATCH: manifest says %d file(s), parts yielded %d'
              % (expect, len(files)))
        return False
    return not bad and not errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', default='.', help='directory holding the parts')
    ap.add_argument('cmd', choices=['verify', 'extract'])
    ap.add_argument('target', nargs='?')
    a = ap.parse_args()

    token, paths = read_parts(a.dir)
    expect = None
    mp = os.path.join(a.dir, 'PART2_MANIFEST.json')
    if os.path.isfile(mp):
        man = json.load(open(mp))
        if man.get('token') != token:
            sys.exit('E_TOKEN_MISMATCH: manifest token %s, parts carry %s'
                     % (man.get('token'), token))
        expect = man.get('files')

    print('token %s · %d part(s)' % (token, len(paths)))
    files, errs = parse(token, paths)
    ok = report(files, errs, expect)

    if not ok:
        print('\nRESULT: NOT READY - do not install from this. Fetch the parts again.')
        return 1
    if a.cmd == 'verify':
        print('\nRESULT: READY')
        return 0

    if not a.target:
        sys.exit('extract needs a target directory')
    for f in files:
        dst = os.path.join(a.target, f['path'])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'wb') as fh:
            fh.write(f['content'])
    print('\nwritten: %d to %s\nRESULT: READY' % (len(files), a.target))
    return 0


if __name__ == '__main__':
    sys.exit(main())
