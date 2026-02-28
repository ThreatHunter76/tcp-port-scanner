import socket
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

target = input("Enter target IP address: ")
start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

log_file = "scan_results.log"

print(f"\nScanning {target} from port {start_port} to {end_port}...\n")

open_ports = []

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.3)

        result = s.connect_ex((target, port))

        if result == 0:
            print(f"✅ Port {port} is OPEN")
            open_ports.append(port)

        s.close()

    except:
        pass

with open(log_file, "a") as f:
    f.write("\n" + "=" * 50 + "\n")
    f.write(f"Scan Time: {datetime.now()}\n")
    f.write(f"Target: {target}\n")
    f.write(f"Range: {start_port}-{end_port}\n")
    f.write("=" * 50 + "\n")

    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(scan_port, range(start_port, end_port + 1))

    for port in open_ports:
        f.write(f"Port {port} is OPEN\n")

print("\nScan Complete.")
print("Open ports:", open_ports if open_ports else "None")
print(f"Results saved in: {log_file}")