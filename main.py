import requests

SERVER_IP = "45.235.98.64"
SERVER_PORT = 27021
API_KEY = "9bb73d65029bcc2f555c64fc8c0d5838a9987e65356f71eb6960ca8014c659d4"
WEBHOOK = "https://discord.com/api/webhooks/1583303329927274519/DJAjRM7FCaIAPt16AgK9BokKcK7bQWqQJ_HMpfPst7KACaHyyumjVivLDnkDwKXjR_g0"

try:
    r = requests.get("https://thegamestracker.com/server_info/" + SERVER_IP + ":" + str(SERVER_PORT) + "?apikey=" + API_KEY, timeout=15)
    data = r.json()

    if data.get("status") == 200:
        name = data.get("hostname", "LITTO G #2")
        mapa = data.get("map", "?")
        players = data.get("players", [])
        jug = len(players) if isinstance(players, list) else data.get("players", 0)
        maximo = data.get("maxplayers", 0)
        content = "**" + name + "**\nIP: " + SERVER_IP + ":" + str(SERVER_PORT) + "\nJugadores: " + str(jug) + "/" + str(maximo) + "\nMapa: " + mapa + "\nSumate!"
    else:
        content = "**LITTO G #2** | IP: " + SERVER_IP + ":" + str(SERVER_PORT) + " | Server offline"
except:
    content = "**LITTO G #2** | IP: " + SERVER_IP + ":" + str(SERVER_PORT) + " | Server offline"

requests.post(WEBHOOK, json={"username": "Litto G", "content": content})   
