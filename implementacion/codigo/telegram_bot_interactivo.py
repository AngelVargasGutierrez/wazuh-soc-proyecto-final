#!/usr/bin/env python3
"""
Bot interactivo de Telegram para el SOC Wazuh — BORRADOR DE DISEÑO.

Se ejecuta como proceso independiente del envío automático de alertas
(custom-telegram), al cual NO reemplaza: ese canal sigue empujando alertas
de alta severidad sin intervención del usuario. Este bot solo responde
comandos explícitos cuando alguien los escribe en el chat.

Requiere la variable de entorno TELEGRAM_BOT_TOKEN (no incluir el token
en texto plano en este archivo ni en el repositorio).
"""
import os
import subprocess
import requests
import time

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"
AGENT_CONTROL = "/var/ossec/bin/agent_control"
ALERTS_JSON = "/var/ossec/logs/alerts/alerts.json"


def send(chat_id, text):
    requests.post(f"{API}/sendMessage", data={"chat_id": chat_id, "text": text})


def cmd_estado(chat_id):
    out = subprocess.run([AGENT_CONTROL, "-l"], capture_output=True, text=True).stdout
    send(chat_id, out[:4000])


def cmd_alertas(chat_id, n=5):
    # Lee las últimas N alertas del log de alertas (JSON por línea).
    try:
        with open(ALERTS_JSON, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()[-n:]
        send(chat_id, "".join(lines)[:4000] or "Sin alertas recientes.")
    except FileNotFoundError:
        send(chat_id, "No se encontró el log de alertas.")


def cmd_ayuda(chat_id):
    send(chat_id,
         "/estado — lista de agentes y conectividad\n"
         "/alertas — últimas alertas registradas\n"
         "/fim — últimos cambios de integridad detectados\n"
         "/ayuda — este mensaje")


def handle_update(update):
    msg = update.get("message", {})
    chat_id = msg.get("chat", {}).get("id")
    text = (msg.get("text") or "").strip()
    if not chat_id or not text:
        return
    if text.startswith("/estado"):
        cmd_estado(chat_id)
    elif text.startswith("/alertas"):
        cmd_alertas(chat_id)
    elif text.startswith("/ayuda") or text.startswith("/start"):
        cmd_ayuda(chat_id)


def main():
    offset = None
    while True:
        params = {"timeout": 30}
        if offset:
            params["offset"] = offset
        resp = requests.get(f"{API}/getUpdates", params=params, timeout=35).json()
        for update in resp.get("result", []):
            offset = update["update_id"] + 1
            handle_update(update)
        time.sleep(1)


if __name__ == "__main__":
    main()
