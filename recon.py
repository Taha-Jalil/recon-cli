import sys
import subprocess
import argparse

parser = argparse.ArgumentParser(description="A CLI wrapper of nmap, WIP for a non-wrapped port scanner")
parser.add_argument("target", type=str, help="target is the Host or IP you wish to scan")
parser.add_argument("-p", "--ports", type=str, help="Specify to nmap what ports to scan")
parser.add_argument("-o", "--output", type=str, help="Also write the results to this file, in the same format as the screen output")
args = parser.parse_args()
def run_scan(target,ports):
    cmd = ["nmap","-sV",target]
    if ports:
        cmd.extend(["-p",ports])
    try:
        result = subprocess.run(cmd,capture_output=True, text=True)
    except FileNotFoundError:
        print("nmap not found, is it installed and on your PATH?")
        sys.exit(1)
    return result.stdout
def parse_output(raw):
    ls = []
    for line in raw.splitlines():
        parts = line.split()
        if len(parts) < 3:
            continue
        elif parts[1] == "open":
            port = parts[0]
            service = parts[2]
            version = " ".join(parts[3:])
            ls.append((port,service,version))
    return ls

def print_results(results):
    for res in results:
        print(f"{res[0]}\t{res[1]}\t{res[2]}")
raw = run_scan(args.target,args.ports)
results = parse_output(raw)
print_results(results)