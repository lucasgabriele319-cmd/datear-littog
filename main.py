import requests
import socket

SERVER_IP = "45.235.98.64"
SERVER_PORT = 27021
WEBHOOK = "https://discord.com/api/webhooks/1583303329927274519/DJAjRM7FCaIAPt16AgK9BokKcK7bQWqQJ_HMpfPst7KACaHyyumjVivLDnkDwKXjR_g0"

def query_a2s(ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(5)
        s.sendto(b'\xFF\xFF\xFF\xFF\x54\x53\x20\x53\x74\x61\x74\x75\x73\x20\x52\x65\x71\x75\x65\x73\x74', (ip, port))
        data = s.recv(4096)
        s.close()
        if data[4] == 0xD2:
            name = data[6:data.index(b'\x00', 6)].decode('utf-8', errors='ignore')
            mapa = data[data.index(b'\x00', 6)+1:data.index(b'\x00', data.index(b'\x00', 6)+1)].decode('utf-8', errors='ignore')
            idx = data.index(b'\x00', data.index(b'\x00', data.index(b'\x00', 6)+1)+1)
            jugadores = data[idx+1]
            maximo = data[idx+2]
            return name, mapa, jugadores, maximo
    except:
        return None

result = query_a2s(SERVER_IP, SERVER_PORT)

if result:
    name, mapa, jug, maximo = result
    content = "**" + name + "**\nIP: " + SERVER_IP + ":" + str(SERVER_PORT) + "\nJugadores: " + str(jug) + "/" + str(maximo) + "\nMapa: " + mapa + "\nSumate!"
else:
    content = "**LITTO G #2** | IP: " + SERVER_IP + ":" + str(SERVER_PORT) + " | Server offline"

requests.post(WEBHOOK, json={"username": "Litto G", "content": content})   
