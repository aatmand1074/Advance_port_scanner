import argparse
from common_scanner import threaded_scan

parser = argparse.ArgumentParser(description="CLI Port Scanner with threading.")
parser.add_argument('--ips', nargs='+', required=True, help='List of IP addresses')
parser.add_argument('--start-port', type=int, required=True, help='Start of port range')
parser.add_argument('--end-port', type=int, required=True, help='End of port range')

args = parser.parse_args()

for ip in args.ips:
    print(f"\n🔍 Scanning {ip} ({args.start_port}-{args.end_port})")
    results = threaded_scan(ip, range(args.start_port, args.end_port + 1))
    for r in results:
        print(r)

print("\n✅ Scan completed. Results saved to scan_results.txt")