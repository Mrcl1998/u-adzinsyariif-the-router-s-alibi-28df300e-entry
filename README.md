# The Router's Alibi

A make.fun one-liner entry: a single comedic line, spoken in the voice of
a WiFi router explaining why it dropped the connection at exactly the
wrong moment.

## The line

> My alibi is airtight: I was rebooting, which is router for "hiding in
> the bathroom during the important bit."

## How it works

`main.py` (pure Python standard library, no network, no arguments)
writes that one line to `/output/entry.txt` — 109 characters, one line,
no trailing newline. It checks the gate itself first: the text must be
non-empty, a single line, and at most 140 characters.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
