from common_scanner import threaded_scan

ip = input("Enter IP address to scan: ")
services_input = input("Enter services to scan (comma separated, e.g., http,ssh): ")
services = [s.strip().lower() for s in services_input.split(',')]

service_ports = {
    "http": [80, 8080],
    "https": [443],
    "ftp": [21],
    "ssh": [22],
    "telnet": [23],
    "smtp": [25],
    "dns": [53]
}

ports_to_scan = []
for s in services:
    ports_to_scan.extend(service_ports.get(s, []))

if not ports_to_scan:
    print("❌ No valid service ports found. Exiting.")
else:
    print(f"\n🔍 Scanning {ip} for services: {', '.join(services)}")
    results = threaded_scan(ip, ports_to_scan, only_services=services)
    for r in results:
        print(r)
    print("\n✅ Scan complete.")