import requests

SERVER_IP = "45.235.98.64"
SERVER_PORT = 27021
WEBHOOK = "https://discord.com/api/webhooks/1583303329927274519/DJAjRM7FCaIAPt16AgK9BokKcK7bQWqQJ_HMpfPst7KACaHyyumjVivLDnkDwKXjR_g0"

try:
    r = requests.get("https://xcstrike.com/api/v1/server/" + SERVER_IP + "/" + str(SERVER_PORT), timeout=10)
    data = r.json()

    if data.get("ok"):
        s = data["server"]
        name = s.get("hostname", "LITTO G #2")
        mapa = s.get("map", "?")
        jug = s.get("players", {}).get("current", 0)
        maximo = s.get("players", {}).get("max", 0)
        content = "**" + name + "**\nIP: " + SERVER_IP + ":" + str(SERVER_PORT) + "\nJugadores: " + str(jug) + "/" + str(maximo) + "\nMapa: " + mapa + "\nSumate!"
    else:
        content = "**LITTO G #2** | IP: " + SERVER_IP + ":" + str(SERVER_PORT) + " | Server offline"
except:
    content = "**LITTO G #2** | IP: " + SERVER_IP + ":" + str(SERVER_PORT) + " | Server offline"

requests.post(WEBHOOK, json={"username": "Litto G", "content": content})   
