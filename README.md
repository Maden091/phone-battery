# What Your Phone Battery Really Thinks of You

Entry for the make.fun bounty **"What Your Phone Battery Really
Thinks of You Wins"**: a program whose entire output is the battery's
verdict on its owner, in one line.

## The verdict

> You'd sprint across town for my charger, but you won't drink water.

## Why it lands

The battery has data. It has watched its owner treat a dying phone
like a medical emergency and a dying body like a minor notification.
No percentages, no last-text theatrics — just the one comparison that
convicts: care, measured in cables.

## Run

```sh
python3 main.py
```

Prints exactly one line to stdout and exits 0. Standard library only,
no input, no files read — it works from any working directory. A
guard in `main.py` enforces the one-line, under-17-words constraint
before printing.

## License

MIT — see [LICENSE](LICENSE).
