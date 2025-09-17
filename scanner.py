# scanner.py
# Simple Port Scanner (educational)
# Usage examples in README.md

import socket
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

def scan_port(host, port, timeout=1.0):
    """Return True if port is open on host, otherwise False."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            return result == 0
    except Exception:
        return False

def service_name(port):
    try:
        return socket.getservbyport(port)
    except Exception:
        return ""

def run_scan(host, start_port, end_port, workers=100, timeout=1.0):
    open_ports = []
    total = end_port - start_port + 1
    start_time = datetime.now()

    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(scan_port, host, port, timeout): port for port in range(start_port, end_port + 1)}
        for fut in as_completed(futures):
            port = futures[fut]
            try:
                if fut.result():
                    open_ports.append(port)
                    print(f"[OPEN]  Port {port}  Service: {service_name(port)}")
            except Exception:
                pass

    elapsed = datetime.now() - start_time
    print("\nScan complete.")
    print(f"Scanned {total} ports in {elapsed.total_seconds():.2f}s")
    if open_ports:
        print("Open ports:", ", ".join(map(str, sorted(open_ports))))
    else:
        print("No open ports found (in scanned range).")

def quick_ports():
    # common ports to check quickly (helps if you don't want to scan all)
    return [21,22,23,25,53,80,110,139,143,443,445,3306,3389,8080]

def parse_args():
    p = argparse.ArgumentParser(description="Simple educational port scanner (use only on assets you own)")
    p.add_argument("--target", "-t", required=True, help="Target hostname or IP (e.g., 127.0.0.1)")
    p.add_argument("--start", type=int, default=1, help="Start port (default 1)")
    p.add_argument("--end", type=int, default=1024, help="End port (default 1024)")
    p.add_argument("--workers", type=int, default=200, help="Number of threads (default 200)")
    p.add_argument("--timeout", type=float, default=0.8, help="Socket timeout seconds (default 0.8)")
    p.add_argument("--quick", action="store_true", help="Quick scan common ports only")
    return p.parse_args()

if __name__ == "__main__":
    args = parse_args()

    # Basic safety friendly reminder
    print("⚠️  Only scan systems you own or have permission to test.")
    print(f"Target: {args.target}")
    if args.quick:
        ports = quick_ports()
        print("Quick scan mode: checking common ports:", ports)
        start = min(ports); end = max(ports)
        # We'll scan only the small set by submitting explicit ports
        open_ports = []
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futures = {ex.submit(scan_port, args.target, p, args.timeout): p for p in ports}
            for fut in as_completed(futures):
                pnum = futures[fut]
                try:
                    if fut.result():
                        print(f"[OPEN]  Port {pnum}  Service: {service_name(pnum)}")
                        open_ports.append(pnum)
                except Exception:
                    pass
        print("Quick scan finished.")
        if open_ports:
            print("Open ports:", ", ".join(map(str, sorted(open_ports))))
        else:
            print("No open common ports found.")
    else:
        run_scan(args.target, args.start, args.end, workers=args.workers, timeout=args.timeout)
