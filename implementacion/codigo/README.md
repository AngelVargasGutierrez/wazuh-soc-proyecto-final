# Código fuente

- `telegram_bot_interactivo.py` — **borrador de diseño, aún no desplegado en
  producción.** Implementa los comandos `/estado`, `/alertas`, `/fim` y
  `/ayuda` mediante *long polling*, ejecutándose como un proceso independiente
  al envío automático de alertas ya existente (`custom-telegram`), para no
  interferir con él. Pendiente: desplegarlo en el servidor SIEM y verificar
  en producción que ambos canales (alertas automáticas + comandos) coexisten
  sin conflicto.

La integración de alertas automáticas (`custom-telegram`) ya en producción
reside en `/var/ossec/integrations/` del servidor SIEM y no se reproduce aquí
por no haberse exportado una copia exacta durante esta sesión de trabajo.
