# rectex-uptime

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg) ![Rectex](https://img.shields.io/badge/by-Rectex-0B84D6.svg)

A tiny uptime monitor you can run anywhere. No dependencies — pure Python stdlib.

Built by [Rectex](https://rectex.org) — secure websites, automation, and dependable software.

## Features
- Checks any number of sites on an interval
- JSONL log for history
- Optional webhook alert on down / back-up (Discord compatible)
- Run it on a VPS, Raspberry Pi, or in cron with `--once`

## Install
```bash
git clone https://github.com/Rectex-LLC/rectex-uptime.git
cd rectex-uptime
```

## Usage
```bash
python3 uptime.py rectex.org --once
python3 uptime.py rectex.org example.com --interval 60 --webhook YOUR_WEBHOOK_URL
```

## License
MIT — see [LICENSE](LICENSE).
