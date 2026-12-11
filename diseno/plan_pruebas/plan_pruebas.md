# Plan de pruebas

## 1. Pruebas de FIM (completadas)

| Caso | Acción | Resultado esperado | Estado |
|---|---|---|---|
| FIM-01 | Crear/modificar un archivo en un directorio monitoreado (Linux) | Alerta FIM en wazuh-dashboard y Telegram | Completado |
| FIM-02 | Crear/modificar un archivo en un directorio monitoreado (Windows) | Alerta FIM en wazuh-dashboard y Telegram | Completado |
| FIM-03 | Verificar who-data (usuario/proceso) en la alerta | El campo who-data identifica al usuario responsable | Completado |

## 2. Pruebas de SCA — paridad Windows/Linux (en verificación final)

| Caso | Acción | Resultado esperado | Estado |
|---|---|---|---|
| SCA-01 | Verificar política SCA activa en agentes Linux (por defecto) | Reporte de cumplimiento visible en el dashboard | Completado |
| SCA-02 | Habilitar el bloque `<sca>` en `ossec.conf` del agente Windows | El agente reporta hallazgos SCA equivalentes a Linux | En verificación |
| SCA-03 | Forzar un escaneo SCA bajo demanda (`sca_scan_request`) | El escaneo se ejecuta y actualiza el reporte | Pendiente de ejecución final |

## 3. Pruebas de inyección SQL y XSS (en ejecución)

| Caso | Payload de prueba | Campo objetivo | Resultado esperado |
|---|---|---|---|
| SQLi-01 | `' OR '1'='1` | Formulario de login (Sitio3-DB / app PHP) | Registro en log de errores SQL; alerta Wazuh (familia de reglas SQL, p. ej. 61071) |
| SQLi-02 | `' UNION SELECT NULL,NULL-- -` | Campo de búsqueda / parámetro GET | Error de sintaxis SQL visible en logs; alerta Wazuh |
| XSS-01 | `<script>alert(1)</script>` | Campo de comentario/formulario reflejado | Payload reflejado sin saneamiento en la respuesta HTTP; evidencia en logs del servidor web |
| XSS-02 | `<img src=x onerror=alert(1)>` | Campo de texto almacenado | Payload persistido y ejecutado al recargar la página; evidencia en logs |

Los resultados finales de estos casos (capturas del payload enviado y de la
alerta generada en Wazuh) se documentarán en el Anexo C del informe principal
una vez completada su ejecución.

## 4. Pruebas del bot de Telegram (en desarrollo)

| Caso | Acción | Resultado esperado |
|---|---|---|
| BOT-01 | Enviar `/estado` al bot | Responde con la lista de agentes y su conectividad |
| BOT-02 | Enviar `/alertas` al bot | Responde con las últimas alertas de severidad alta |
| BOT-03 | Generar una alerta FIM sin interactuar con el bot | El bot envía la notificación automáticamente (push), confirmando que el comando interactivo no reemplaza la alerta automática |
