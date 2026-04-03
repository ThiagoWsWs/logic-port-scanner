import socket
from threading import Thread

ip = input("Digite o IP: ")

def scan_port(porta):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    
    if s.connect_ex((ip, porta)) == 0:
        print(f"Porta {porta} ABERTA")
    
    s.close()

for porta in range(1, 1025):
    t = Thread(target=scan_port, args=(porta,))
    t.start()