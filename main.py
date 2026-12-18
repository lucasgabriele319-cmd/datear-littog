import requests
IP="45.235.98.64"
PU="27021"
KEY="9bb73d65029bcc2f555c64fc8c0d5838a9987e65356f71eb6960ca8014c659d4"
WH="https://discord.com/api/webhooks/1583303329927274519/DJAjRM7FCaIAPt16AgK9BokKcK7bQWqQJ_HMpfPst7KACaHyyumjVivLDnkDwKXjR_g0"
NL=chr(10)
try:
 url="https://thegamestracker.com/server_info/"+IP+":"+PU+"?apikey="+KEY
 d=requests.get(url,timeout=15).json()
 if d.get("status")==200:
  jug=str(d.get("online_players",0))
  maximo=str(d.get("max_players",0))
  mapa=d.get("map","?")
  c="**LITTO G #2 | PUBLICO | ARGENTINA**"
  c=c+NL+"IP: "+IP+":"+PU
  c=c+NL+"Jugadores: "+jug+"/"+maximo
  c=c+NL+"Mapa: "+mapa
  c=c+NL+"Sumate!"
 else:
  c="**LITTO G #2** | Server offline"
except:
 c="**LITTO G #2** | Server offline"
requests.post(WH,json={"username":"Litto G","content":c})   
