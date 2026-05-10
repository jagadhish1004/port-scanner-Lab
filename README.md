# Professional Python Port Scanner

Save this file as:

```bash
src/port_scanner/port_scanner.py
```

---

```python
#!/usr/bin/env python3

import socket
import argparse
import concurrent.futures
from datetime import datetime

BANNER = r'''
██████╗  ██████╗ ██████╗ ████████╗
██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝
██████╔╝██║   ██║██████╔╝   ██║
██╔═══╝ ██║   ██║██╔══██╗   ██║
██║     ╚██████╔╝██║  ██║   ██║
╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝

 Professional Python Port Scanner
 Author: JAGADISH
'''


def scan_port(target, port, timeout):
    """
    Scan a single TCP port.
    """

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        result = sock.connect_ex((target, port))

        if result == 0:
            try:
                banner = sock.recv(1024).decode(errors='ignore').strip()
            except:
                banner = "No banner"

            print(f"[OPEN] Port {port} | Banner: {banner}")

        sock.close()

    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user")
        exit()

    except socket.gaierror:
        print("[!] Hostname could not be resolved")
        exit()

    except socket.error:
        print("[!] Could not connect to server")
        exit()



def parse_ports(port_range):
    """
    Parse port range.
    Example: 1-1000
    """

    start, end = port_range.split('-')
    return range(int(start), int(end) + 1)



def main():

    print(BANNER)

    parser = argparse.ArgumentParser(
        description="Professional Python TCP Port Scanner"
    )

    parser.add_argument(
        "target",
        help="Target IP or hostname"
    )

    parser.add_argument(
        "--ports",
        default="1-100",
        help="Port range (default: 1-100)"
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=0.5,
        help="Socket timeout (default: 0.5)"
    )

    parser.add_argument(
        "--threads",
        type=int,
        default=100,
        help="Number of threads (default: 100)"
    )

    args = parser.parse_args()

    target = args.target
    timeout = args.timeout

    ports = parse_ports(args.ports)

    print(f"[i] Target      : {target}")
    print(f"[i] Port Range  : {args.ports}")
    print(f"[i] Threads     : {args.threads}")
    print(f"[i] Timeout     : {timeout}s")
    print(f"[i] Started At  : {datetime.now()}")
    print("-" * 60)

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as executor:
        for port in ports:
            executor.submit(scan_port, target, port, timeout)

    print("-" * 60)
    print(f"[✓] Scan completed at {datetime.now()}")


if __name__ == "__main__":
    main()
```

---

# How To Run

## Basic Scan

```bash
python3 src/port_scanner/port_scanner.py 127.0.0.1
```

---

## Scan Custom Ports

```bash
python3 src/port_scanner/port_scanner.py 127.0.0.1 --ports 1-1000
```

---

## Fast Multithreaded Scan

```bash
python3 src/port_scanner/port_scanner.py 127.0.0.1 --ports 1-5000 --threads 300
```

---

## Scan Remote Target

```bash
python3 src/port_scanner/port_scanner.py scanme.nmap.org --ports 1-1000
```

---

# Features Included

* Multithreaded scanning
* Banner grabbing
* Custom port ranges
* Configurable timeout
* Professional CLI arguments
* Error handling
* Fast TCP connect scanning
* Ethical and educational usage

---

# Recommended requirements.txt

Create:

```bash
requirements.txt
```

Content:

```txt
colorama
```

---

# Recommended Git Commands

```bash
git add .
git commit -m "Improved professional multithreaded port scanner"
git push
```

---

# Ethical Usage Notice

Use this tool only on systems you own or have explicit authorization to test.
Unauthorized scanning may violate laws and organizational policies.
