#!/usr/bin/env python3
"""
Educational port scanner (connection check only).

Important:
- Only scan hosts you own or have explicit permission to test.
- This checks whether a TCP port is open by trying to connect.
"""

import argparse
import socket
import sys
from typing import Iterable


def parse_ports(ports_str: str) -> Iterable[int]:
    """
    Supports:
      - "22,80,443"
      - "1-1024"
    """
    ports_str = ports_str.strip()
    if "-" in ports_str:
        start, end = ports_str.split("-", 1)
        return range(int(start), int(end) + 1)
    return [int(p) for p in ports_str.split(",") if p.strip()]


def scan_port(host: str, port: int, timeout: float) -> bool:
    """
    Returns True if TCP connection succeeds, else False.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            # connect_ex returns 0 on success
            return result == 0
    except KeyboardInterrupt:
        raise
    except Exception:
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Educational TCP port scanner (permission required)."
    )
    parser.add_argument("host", help="Target IP or hostname")
    parser.add_argument(
        "--ports",
        default="1-1024",
        help="Ports to scan: e.g. '22,80,443' or '1-1024' (default: 1-1024)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=0.5,
        help="Socket timeout in seconds (default: 0.5)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=200,
        help="Max ports to scan (default: 200) to reduce noise",
    )

    args = parser.parse_args()

    ports = list(parse_ports(args.ports))
    ports = ports[: args.limit]  # safety limit

    print(f"[i] Target: {args.host}")
    print(f"[i] Scanning {len(ports)} ports (from {args.ports}, limited by --limit={args.limit})")
    print(f"[i] Timeout per port: {args.timeout}s")
    print("[i] Results:")

    any_open = False
    try:
        for port in ports:
            open_now = scan_port(args.host, port, args.timeout)
            if open_now:
                any_open = True
                print(f"  - OPEN: {port}")
    except KeyboardInterrupt:
        print("\n[i] Interrupted by user.")
        sys.exit(1)

    if not any_open:
        print("  (No open ports found in the scanned range.)")


if __name__ == "__main__":
    main()
