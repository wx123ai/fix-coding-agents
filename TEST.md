# How this entry was checked

## Compile

```bash
python3 -m py_compile main.py
```

Finishes silently, with no errors.

## Run twice, compare bytes

```bash
rm -rf /tmp/out-fix-agents-1 /tmp/out-fix-agents-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-fix-agents-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-fix-agents-2 python3 main.py
cmp /tmp/out-fix-agents-1/entry.txt /tmp/out-fix-agents-2/entry.txt
```

`cmp` stays quiet: the two outputs are byte-identical. `main.py`
writes a fixed string only — no clock, no random numbers, no
downloads — so the same source always yields the same text.

## Gate

```bash
python3 -c "t=open('/tmp/out-fix-agents-1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
wc -c /tmp/out-fix-agents-1/entry.txt
```

The entry is one line, 177 characters, inside the required
under-200 character limit, with no trailing newline.

## Actual run (2026-12-08)

Ran the commands above: `py_compile` silent, `cmp` quiet
(byte-identical), entry 177 characters / 181 bytes (the two em
dashes are 2 bytes each in UTF-8). Read-back of
`/tmp/out-fix-agents-1/entry.txt` matches the sentence quoted in
`README.md` word for word.
