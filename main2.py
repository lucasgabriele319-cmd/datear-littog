import requests
WH="https://discord.com/api/webhooks/1583303329927274519/DJAjRM7FCaIAPt16AgK9BokKcK7bQWqQJ_HMpfPst7KACaHyyumjVivLDnkDwKXjR_g0"
NL=chr(10)
c="━━━━━━━━━━━━━━━━━━━━━━"
c=c+NL+"🎮 **LITTO G #1 | AUTOMIX 3VS3 | ARGENTINA**"
c=c+NL+"━━━━━━━━━━━━━━━━━━━━━━"
c=c+NL+"📍 IP: 45.235.98.68:27021"
c=c+NL+"👥 Jugadores: x/12"
c=c+NL+"⚡ Sumate!"
c=c+NL+"━━━━━━━━━━━━━━━━━━━━━━"
requests.post(WH,json={"username":"Litto G","content":c})   
