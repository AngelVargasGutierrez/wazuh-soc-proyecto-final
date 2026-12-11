# Código fuente

## Generación de los documentos del proyecto

- `build_informe.js` (Node.js + librería `docx`) — genera el informe principal
  (`investigacion/informe.docx`), incluyendo la carátula EPIS/APA7 y el
  Anexo A con las 48 figuras de evidencia. Uso:
  `node build_informe.js <salida.docx> <logo.png>`
- `anexos_data.js` — lista de 48 capturas (`implementacion/evidencias/`) con
  su descripción, consumida por `build_informe.js` para generar el Anexo A.
- `build_matriz.py` (openpyxl) — genera `investigacion/matriz_revision.xlsx`
  con el formato de columnas y estilo de la matriz de revisión de literatura.
- `build_diagram.py` (matplotlib) — genera el diagrama de red
  (`diseno/diagramas/diagrama_red.png`) a partir de la arquitectura descrita
  en `diseno/arquitectura/`.
- `build_pptx.py` (python-pptx) — genera `presentacion/presentacion.pptx`
  (10 diapositivas), incrustando el diagrama de red generado por
  `build_diagram.py`.

## Integración y automatización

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
Los scripts de despliegue del servidor (remediación de estabilidad, SSH)
están en `../scripts/`, y los fragmentos de configuración en
`../configuraciones/`.
