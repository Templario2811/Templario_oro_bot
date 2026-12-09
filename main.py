
import os
import json
import urllib.request

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def enviar_mensaje(mensaje):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    datos = json.dumps({
        "chat_id": CHAT_ID,
        "text": mensaje
    }).encode("utf-8")

    solicitud = urllib.request.Request(
        url,
        data=datos,
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(solicitud) as respuesta:
        return respuesta.read().decode("utf-8")

if __name__ == "__main__":
    enviar_mensaje(
        "⚔️ TEMPLARIO TRADING BOT\n"
        "Conexión establecida.\n"
        "Pares: EUR/USD y USD/JPY.\n"
        "Esperando configuración del analizador."
    )
