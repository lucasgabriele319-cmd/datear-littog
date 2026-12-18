import requests
WH="https://discord.com/api/webhooks/1583303329927274519/DJAjRM7FCaIAPt16AgK9BokKcK7bQWqQJ_HMpfPst7KACaHyyumjVivLDnkDwKXjR_g0"
NL=chr(10)
c="━━━━━━━━━━━━━━━━━━━━━━"
c=c+NL+"🎮 **LITTO G #2 | PUBLICO | ARGENTINA**"
c=c+NL+"━━━━━━━━━━━━━━━━━━━━━━"
c=c+NL+"📍 IP: 45.235.98.64:27021"
c=c+NL+"👥 Jugadores: x/16"
c=c+NL+"⚡ Sumate!"
c=c+NL+"━━━━━━━━━━━━━━━━━━━━━━"
requests.post(WH,json={"username":"Litto G","content":c})   
