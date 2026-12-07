# Unstack — v4 part 2

Five `.txt` parts, none over 15 MB, token `feff9079ffb9`, 1,361 files.

## Run

```bash
python3 -I unstack_part2.py --dir . verify          # check, write nothing
python3 -I unstack_part2.py --dir . extract ./out   # write the tree
```

`verify` must print `RESULT: READY` before you extract. If it does not, fetch
the parts again. **There is no `--force`, by design** — forcing a partial
extract is what produced a tree with 54 files missing and 62 corrupt, which
then installed and reported success.

## Then

```bash
cp -R out/avq_v4 out/MANIFEST_SHA256.tsv out/repair_part2.py out/INSTALL_PART2.md <AvaloqFactory root>/
cd <AvaloqFactory root>
python3 -I repair_part2.py --target .          # report what the bad install left
python3 -I repair_part2.py --target . --apply  # repair it
```

Then paste `INSTALL_PART2.md` into Claude Code at that root.

## What this format fixes

v4's stack matched its markers on a literal `\n` and stored payloads as raw
text. Any line-ending change in transit made records invisible — 54 vanished
silently — and broke end markers on 62 more.

Format AVQ-P2 stores payloads as **base64** and strips **all** whitespace before
decoding, and matches markers with `\s*` at both ends. Converting every line of
every part to CRLF was tested: 1,361 files, 0 bad.

Damage is still caught, per file and by name:

| what happened | what you get |
|---|---|
| a part is absent | `E_MISSING_PARTS: 4 of 5 present; missing part(s) 3` |
| a part is truncated | names the unclosed record, then `COUNT MISMATCH` |
| payload bytes altered | `BAD <n> <path> sha_ok=False` |
| parts from two builds mixed | `E_TOKEN_MISMATCH` |

A clean `verify` means every one of the 1,361 files matched the sha256 taken at
stack time. Nothing less than that is an install.
