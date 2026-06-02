print("=" * 40)
print("      TCP PORT SCANNER")
print("=" * 40)

import socket
import time
from concurrent.futures import ThreadPoolExecutor

target = input("Enter hostname or IP: ").strip()

start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

start_time = time.time()

print(f"\nScanning {target}...\n")


def scan_port(port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((target, port))

        if result == 0:
            message = f"Port {port} is OPEN"
            print(message)

            with open("scan_results.txt", "a") as logfile:
                logfile.write(message + "\n")

        sock.close()

    except Exception:
        pass


with open("scan_results.txt", "w") as logfile:
    logfile.write(f"Scan Results for {target}\n")
    logfile.write("-" * 30 + "\n")


with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan_port, range(start_port, end_port + 1))

end_time = time.time()

print(f"\nScan completed in {end_time - start_time:.2f} seconds")
print("Results saved to scan_results.txt")