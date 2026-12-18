import requests

SERVER_IP = "45.235.98.64"
SERVER_PORT = 27021
WEBHOOK = "https://discord.com/api/webhooks/1583303329927274519/DJAjRM7FCaIAPt16AgK9BokKcK7bQWqQJ_HMpfPst7KACaHyyumjVivLDnkDwKXjR_g0"

content = "**LITTO G #2 | PUBLICO | ARGENTINA**\nIP: " + SERVER_IP + ":" + str(SERVER_PORT) + "\nCS 1.6 | Comunidad\nSlots libres, sumate!"

requests.post(WEBHOOK, json={"username": "Litto G", "content": content})   
