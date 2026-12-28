import os
import requests
import a2s

IP = "45.235.98.68"
PORT = 27021
WH = os.environ["DISCORD_WEBHOOK"]

try:
    info = a2s.info((IP, PORT), timeout=8)

    nombres = "No disponible"

    try:
        players = a2s.players((IP, PORT), timeout=8)
        lista = [
            f"• {p.name}"
            for p in players
            if p.name and p.name.strip()
        ]
        nombres = "\n".join(lista) if lista else "Nadie conectado"

    except Exception as e:
        print("Error consultando jugadores:", e)

    mensaje = (
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🟢 **GAMEROS ARGENTINA #1 | AUTOMIX 3VS3 | ONLINE**\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📍 IP: {IP}:{PORT}\n"
        f"🗺️ Mapa: {info.map_name}\n"
        f"👥 Jugadores: {info.player_count}/12\n"
        "🎮 **Jugadores conectados:**\n"
        f"{nombres}\n"
        "🇦🇷 ¡Sumate a jugar!\n"
        "━━━━━━━━━━━━━━━━━━━━━━"
    )

except Exception as e:
    print("Error:", e)

    mensaje = (
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🔴 **GAMEROS ARGENTINA #1 | AUTOMIX 3VS3 | OFFLINE**\n"
        f"📍 IP: {IP}:{PORT}\n"
        "⚠️ No se pudo consultar el servidor.\n"
        "━━━━━━━━━━━━━━━━━━━━━━"
    )

respuesta = requests.post(
    WH,
    json={
        "username": "GAMEROS ARGENTINA AUTOMIX",
        "content": mensaje
    },
    timeout=15
)

respuesta.raise_for_status()
print("Dateo GAMEROS ARGENTINA AUTOMIX enviado correctamente")
