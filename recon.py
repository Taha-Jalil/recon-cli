import sys
import subprocess
import argparse
parser = argparse.ArgumentParser(description="A CLI wrapper of nmap, WIP for a non-wrapped port scanner")
parser.add_argument("target", type=str, help="target is the Host or IP you wish to scan")
parser.add_argument("-p", "--ports", type=str, help="Specify to nmap what ports to scan")
parser.add_argument("-o", "--output", type=str, help="Also write the results to this file, in the same format as the screen output")
args = parser.parse_args()
cmd = ["nmap","-sV",args.target]
if args.ports:
    cmd.extend(["-p",args.ports])
try:
    result = subprocess.run(cmd,capture_output=True, text=True)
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
    