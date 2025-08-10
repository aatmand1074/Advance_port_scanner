import tkinter as tk
from tkinter import scrolledtext
import subprocess
from common_scanner import threaded_scan
from export_tools import export_to_csv, export_to_excel

def discover_ips():
    output_area.delete(1.0, tk.END)
    discovered = []

    for i in range(1, 255):
        ip = f"192.168.1.{i}"
        result = subprocess.run(["ping", "-n", "1", "-w", "100", ip], stdout=subprocess.DEVNULL)
        if result.returncode == 0:
            discovered.append(ip)

    output_area.insert(tk.END, f"📡 Discovered IPs:\n" + "\n".join(discovered))
    return discovered

def scan_selected():
    selected = ip_entry.get()
    if not selected:
        output_area.insert(tk.END, "\n❌ Please enter IP address to scan.\n")
        return

    results = threaded_scan(selected, range(20, 1024))
    for r in results:
        output_area.insert(tk.END, r + "\n")
    export_to_csv(results)
    export_to_excel(results)
    output_area.insert(tk.END, "\n✅ Results exported to CSV and Excel.\n")

root = tk.Tk()
root.title("Auto Discovery Scanner")
root.geometry("600x500")

tk.Button(root, text="Discover LAN Devices", command=discover_ips).pack(pady=5)

tk.Label(root, text="Enter IP to Scan:").pack()
ip_entry = tk.Entry(root, width=40)
ip_entry.pack()

tk.Button(root, text="Start Scan", command=scan_selected).pack(pady=5)

output_area = scrolledtext.ScrolledText(root, height=20)
output_area.pack(fill="both", expand=True)

root.mainloop()