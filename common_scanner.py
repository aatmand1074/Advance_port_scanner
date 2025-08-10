import socket
import threading
from queue import Queue

lock = threading.Lock()
OUTPUT_FILE = "scan_results.txt"

def get_service_name(port):
    try:
        return socket.getservbyport(port)
    except:
        return "Unknown"

def scan_port(ip, port, result_list, only_services=None):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            result = s.connect_ex((ip, port))
            if result == 0:
                service = get_service_name(port)
                if only_services is None or service in only_services:
                    output = f"{ip}:{port} is OPEN ({service})"
                    result_list.append(output)
                    with lock:
                        with open(OUTPUT_FILE, "a") as f:
                            f.write(output + "\n")
    except:
        pass

def threaded_scan(ip, port_range, thread_count=100, only_services=None):
    q = Queue()
    results = []

    for port in port_range:
        q.put(port)

    def worker():
        while not q.empty():
            port = q.get()
            scan_port(ip, port, results, only_services)
            q.task_done()

    for _ in range(thread_count):
        t = threading.Thread(target=worker)
        t.daemon = True
        t.start()

    q.join()
    return results