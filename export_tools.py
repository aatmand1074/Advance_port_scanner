import csv
import pandas as pd

def export_to_csv(results, filename="scan_results.csv"):
    with open(filename, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["IP Address", "Port", "Service"])
        for entry in results:
            parts = entry.split()
            ip_port = parts[0]
            ip, port = ip_port.split(":")
            service = parts[-1].strip("()")
            writer.writerow([ip, port, service])

def export_to_excel(results, filename="scan_results.xlsx"):
    data = []
    for entry in results:
        parts = entry.split()
        ip_port = parts[0]
        ip, port = ip_port.split(":")
        service = parts[-1].strip("()")
        data.append({"IP Address": ip, "Port": port, "Service": service})
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)