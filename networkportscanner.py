import socket
from datetime import datetime

# Scan only your own system or systems you have permission to test
target = input("Enter target IP/host (e.g. 127.0.0.1): ")

print(f"\nScanning {target}...")
print(f"Started at: {datetime.now()}\n")

try:
    for port in range(1, 1025):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        if result == 0:
            print(f"[+] Port {port} is OPEN")
        sock.close()
except KeyboardInterrupt:
    print("\nScan stopped by user")
except socket.gaierror:
    print("Hostname could not be resolved")
except socket.error:
    print("Could not connect to server")

print("\nScan Completed.")
