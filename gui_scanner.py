import tkinter as tk
from tkinter import messagebox, scrolledtext
from common_scanner import threaded_scan

def start_scan():
    output_area.delete(1.0, tk.END)
    ip = ip_entry.get()
    try:
        port_start = int(start_port_entry.get())
        port_end = int(end_port_entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Port must be an integer.")
        return

    output_area.insert(tk.END, f"🔍 Scanning {ip} from port {port_start} to {port_end}\n\n")
    results = threaded_scan(ip, range(port_start, port_end + 1))
    for r in results:
        output_area.insert(tk.END, r + "\n")
    output_area.insert(tk.END, f"\n✅ Scan complete!\n")

root = tk.Tk()
root.title("Simple Port Scanner")
root.geometry("500x400")

tk.Label(root, text="IP Address:").pack()
ip_entry = tk.Entry(root, width=40)
ip_entry.pack()

tk.Label(root, text="Start Port:").pack()
start_port_entry = tk.Entry(root, width=40)
start_port_entry.pack()

tk.Label(root, text="End Port:").pack()
end_port_entry = tk.Entry(root, width=40)
end_port_entry.pack()

tk.Button(root, text="Start Scan", command=start_scan).pack(pady=10)

output_area = scrolledtext.ScrolledText(root, height=12)
output_area.pack(fill="both", expand=True)

root.mainloop()