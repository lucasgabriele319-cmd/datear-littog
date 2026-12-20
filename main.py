
import os
import requests
import a2s

IP = "45.235.98.64"
PORT = 27021
WH = os.environ["DISCORD_WEBHOOK"]

try:
    info = a2s.info((IP, PORT), timeout=8)

    mensaje = (
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🟢 **LITTO G #2 | SERVIDOR PÚBLICO | ONLINE**\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📍 IP: {IP}:{PORT}\n"
        f"🗺️ Mapa: {info.map_name}\n"
        f"👥 Jugadores: {info.player_count}/{info.max_players}\n"
        "⚡ ¡Sumate a jugar!\n"
        "━━━━━━━━━━━━━━━━━━━━━━"
    )

except Exception as e:
    print("Error:", e)

    mensaje = (
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🔴 **LITTO G #2 | SERVIDOR PÚBLICO | OFFLINE**\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📍 IP: {IP}:{PORT}\n"
        "⚠️ No se pudo consultar el servidor.\n"
        "━━━━━━━━━━━━━━━━━━━━━━"
    )

respuesta = requests.post(
    WH,
    json={"username": "Litto G", "content": mensaje},
    timeout=15
)

respuesta.raise_for_status()
print("Dateo enviado correctamente")
