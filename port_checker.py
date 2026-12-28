import socket

# User se port number lena
port = int(input("Port number daalo: "))

# Localhost ke us port se connect karne ki koshish karna
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(2)
result = sock.connect_ex(("127.0.0.1", port))

# Result ke hisaab se open ya closed batana
if result == 0:
    print(f"Port {port} OPEN hai")
else:
    print(f"Port {port} CLOSED hai")

sock.close()
