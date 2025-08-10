import subprocess

def run_nmap(ip):
    print(f"🛰️ Running Nmap on {ip}...\n")
    try:
        result = subprocess.check_output(["nmap", "-sV", ip], universal_newlines=True)
        print(result)
        with open("nmap_output.txt", "w") as f:
            f.write(result)
        print("✅ Nmap output saved to nmap_output.txt")
    except FileNotFoundError:
        print("❌ Nmap is not installed. Install it from https://nmap.org/download.html")