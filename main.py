import requests

SERVER_IP = "45.235.98.64"
SERVER_PORT = 27021
WEBHOOK = "https://discord.com/api/webhooks/1583303329927274519/DJAjRM7FCaIAPt16AgK9BokKcK7bQWqQJ_HMpfPst7KACaHyyumjVivLDnkDwKXjR_g0"

try:
    url = "https://api.steampowered.com/IGameServersService/GetServerList/v1/"
    params = {
        "key": "EMPTY",
        "limit": 1,
        "filter": "addr=" + SERVER_IP + ":" + str(SERVER_PORT)
    }
    r = requests.get(url, params=params, timeout=10)
    data = r.json()

    servers = data.get("response", {}).get("servers", [])
    if servers:
        s = servers[0]
        name = s.get("name", "LITTO G #2")
        mapa = s.get("map", "desconocido")
        jug = s.get("players", 0)
        maximo = s.get("maxplayers", 0)
        content = "**" + name + "**\nIP: " + SERVER_IP + ":" + str(SERVER_PORT) + "\nJugadores: " + str(jug) + "/" + str(maximo) + "\nMapa: " + mapa + "\nSumate!"
    else:
        content = "**LITTO G #2** | IP: " + SERVER_IP + ":" + str(SERVER_PORT) + " | Server offline"
except:
    content = "**LITTO G #2** | IP: " + SERVER_IP + ":" + str(SERVER_PORT) + " | Server offline"

requests.post(WEBHOOK, json={"username": "Litto G", "content": content})   
