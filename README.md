# Port Scanner (Educational)

A small Python-based port scanner for learning and practicing network reconnaissance.
**Use only on systems you own or have explicit permission to test.**

## Features
- Scan a range of ports or do a quick scan of common ports.
- Multithreaded for faster scanning (uses ThreadPoolExecutor).
- No external dependencies (Python 3 standard library only).

## Run examples
Quick scan of common ports on localhost:
```bash
python scanner.py --target 127.0.0.1 --quick
