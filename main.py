import os
import requests
import a2s

IP = "45.235.98.64"
PORT = 27021
WH = os.environ["DISCORD_WEBHOOK"]

try:
    info = a2s.info((IP, PORT), timeout=8)

    try:
        players = a2s.players((IP, PORT), timeout=8)
        nombres = "\n".join(
            f"• {p.name}" for p in players if p.name.strip()
        ) or "Nadie conectado"
    except Exception as e:
        print("No se pudieron obtener los nombres:", e)
        nombres = "No disponible"

    mensaje = (
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🟢 **GAMEROS ARGENTINA #2 | PÚBLICO | ONLINE**\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📍 IP: {IP}:{PORT}\n"
        f"🗺️ Mapa: {info.map_name}\n"
        f"👥 Jugadores: {info.player_count}/{info.max_players}\n"
        "🎮 **Jugadores conectados:**\n"
        f"{nombres}\n"
        "🇦🇷 ¡Sumate a jugar!\n"
        "━━━━━━━━━━━━━━━━━━━━━━"
    )

except Exception as e:
    print("Error:", e)
    mensaje = (
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🔴 **GAMEROS ARGENTINA #2 | PÚBLICO | OFFLINE**\n"
        f"📍 IP: {IP}:{PORT}\n"
        "⚠️ No se pudo consultar el servidor.\n"
        "━━━━━━━━━━━━━━━━━━━━━━"
    )

respuesta = requests.post(
    WH,
    json={"username": "GAMEROS ARGENTINA", "content": mensaje},
    timeout=15
)
respuesta.raise_for_status()
print("Dateo GAMEROS ARGENTINA enviado correctamente")
