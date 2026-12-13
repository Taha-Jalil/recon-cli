import sys
import subprocess
if len(sys.argv) < 2:
    print("Usage: python recon.py <target>")
    sys.exit(1)
target = sys.argv[1]
try:
    result = subprocess.run(["nmap","-sV",target],capture_output=True, text=True)
except FileNotFoundError:
    print("nmap not found, is it installed and on your PATH?")
    sys.exit(1)
for line in result.stdout.splitlines():
    parts = line.split()
    if len(parts) < 3:
        continue
    elif parts[1] == "open":
        port = parts[0]
        service = parts[2]
        version = " ".join(parts[3:])
        print(f"{port:<10}{service:<12}{version}")
    