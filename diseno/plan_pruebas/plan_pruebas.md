# Plan de pruebas

## 1. Alcance y metodología

Este plan cubre cuatro frentes de prueba, alineados con los requerimientos
RF1–RF6 (`diseno/requerimientos/`): integridad de archivos (FIM),
verificación de configuración de seguridad (SCA), simulación de ataques web
(SQLi/XSS) y el bot interactivo de Telegram. Cada caso documenta la acción
realizada, el resultado esperado, el mecanismo de detección esperado dentro
de Wazuh (regla o módulo) y su estado actual. Todas las pruebas se ejecutan
exclusivamente dentro de la red host-only del laboratorio (`172.30.105.0/24`),
nunca contra sistemas externos (RNF3).

## 2. Pruebas de FIM (completadas)

| Caso | Acción | Resultado esperado | Mecanismo de detección | Estado |
|---|---|---|---|---|
| FIM-01 | Crear/modificar un archivo en un directorio monitoreado (Linux, p. ej. `/etc` o `/var/www`) | Alerta FIM en `wazuh-dashboard` y Telegram en menos de 60 s | Módulo `syscheck`, grupo de reglas `syscheck` | Completado |
| FIM-02 | Crear/modificar un archivo en un directorio monitoreado (Windows, p. ej. `C:\inetpub\wwwroot`) | Alerta FIM equivalente a FIM-01 | Módulo `syscheck` (agente Windows) | Completado |
| FIM-03 | Verificar *who-data* (usuario/proceso) en la alerta | El campo `who-data` identifica al usuario y proceso responsables del cambio | `syscheck` con `whodata="yes"` | Completado |
| FIM-04 | Eliminar un archivo previamente monitoreado | Alerta de tipo "deleted" distinguible de "modified"/"added" | Módulo `syscheck` | Completado |
| FIM-05 | Verificar la latencia entre el cambio real y la alerta visible | Latencia menor a 60 s en ambas plataformas | Comparación de marcas de tiempo (evento del SO vs. alerta en el dashboard) | Completado |

**Resultado parcial:** la cobertura de FIM es consistente entre Linux y
Windows cuando la configuración de `<syscheck>` se replica explícitamente en
ambos agentes (ver `implementacion/configuraciones/ossec_fim_sca_ejemplo.conf`).

## 3. Pruebas de SCA — paridad Windows/Linux (en verificación final)

| Caso | Acción | Resultado esperado | Mecanismo de detección | Estado |
|---|---|---|---|---|
| SCA-01 | Verificar política SCA activa en agentes Linux (por defecto) | Reporte de cumplimiento visible en el módulo **SCA** del dashboard | Módulo `sca`, política CIS por defecto del agente Linux | Completado |
| SCA-02 | Habilitar el bloque `<sca>` en `ossec.conf` del agente Windows | El agente Windows reporta hallazgos SCA con una cantidad de políticas evaluadas comparable a la de los agentes Linux | Módulo `sca` (agente Windows) | En verificación |
| SCA-03 | Forzar un escaneo SCA bajo demanda (`sca_scan_request` vía API o reinicio del agente) | El escaneo se ejecuta de inmediato y actualiza el reporte sin esperar al intervalo de 12 h configurado | API de Wazuh / módulo `sca` | Pendiente de ejecución final |
| SCA-04 | Comparar la cantidad de controles "passed"/"failed" entre Windows y Linux | Diferencia documentada y justificada (no se espera paridad numérica exacta, sino cobertura equivalente del mecanismo) | Reporte comparativo manual a partir del módulo SCA | Pendiente |

**Criterio de cierre de RF5:** se considera alcanzada la paridad cuando el
agente Windows presenta un reporte SCA visible y navegable en el dashboard
con el mismo nivel de detalle (política, control, estado, razón del
cumplimiento/incumplimiento) que los agentes Linux, independientemente de
que el número exacto de controles evaluados difiera por tratarse de
plataformas distintas.

## 4. Pruebas de inyección SQL y XSS (en ejecución)

| Caso | Payload de prueba | Campo objetivo | Resultado esperado | Regla Wazuh esperada |
|---|---|---|---|---|
| SQLi-01 | `' OR '1'='1` | Formulario de login (Sitio3-DB / app PHP en CLIENTE2-LINUX-WEB) | Registro en el log de errores SQL; autenticación no debe completarse de forma anómala | Familia de reglas web/SQL (p. ej. 31xxx "web attack" o 61071 según decoder activo) |
| SQLi-02 | `' UNION SELECT NULL,NULL-- -` | Campo de búsqueda / parámetro GET | Error de sintaxis SQL visible en logs del servidor de aplicación | Regla de ataque web por firma de patrón SQL |
| SQLi-03 | `1; DROP TABLE usuarios--` (solo contra una tabla de prueba descartable) | Parámetro numérico sin validar | Error de sintaxis o rechazo registrado; **nunca ejecutado contra datos reales del laboratorio** | Regla de ataque web / alerta de integridad si la tabla fuera monitoreada |
| XSS-01 | `<script>alert(1)</script>` | Campo de comentario/formulario reflejado | Payload reflejado sin saneamiento en la respuesta HTTP; evidencia en logs del servidor web | Regla de detección de patrón `<script>` en logs de acceso/aplicación |
| XSS-02 | `<img src=x onerror=alert(1)>` | Campo de texto almacenado | Payload persistido y ejecutado al recargar la página; evidencia en logs | Regla de detección de patrón XSS en logs de aplicación |
| XSS-03 | `"><svg onload=alert(1)>` | Parámetro reflejado en atributo HTML | Variante de evasión de saneamiento básico reflejada sin codificar | Regla de detección de patrón XSS |

**Procedimiento de ejecución:** cada payload se envía desde `ATACANTE-POC`
(172.30.105.151) hacia `CLIENTE2-LINUX-WEB` (172.30.105.152) mediante el
formulario web expuesto, documentando con captura de pantalla (1) el payload
enviado, (2) la respuesta HTTP recibida y (3) la alerta (o ausencia de
alerta) generada en `wazuh-dashboard`. Los resultados finales de estos casos
se documentarán en el Anexo correspondiente del informe principal una vez
completada su ejecución; a la fecha de esta versión del repositorio, la
ejecución está en curso y no se reporta como cerrada para evitar presentar
evidencia incompleta como definitiva.

## 5. Pruebas del bot de Telegram (en desarrollo)

| Caso | Acción | Resultado esperado | Estado |
|---|---|---|---|
| BOT-01 | Enviar `/estado` al bot | Responde con la lista de agentes y su conectividad (activo/desconectado) | Pendiente de despliegue |
| BOT-02 | Enviar `/alertas` al bot | Responde con las últimas alertas de severidad alta (nivel ≥ 10) | Pendiente de despliegue |
| BOT-03 | Enviar `/fim` al bot | Responde con los últimos cambios de integridad de archivos detectados | Pendiente de despliegue |
| BOT-04 | Enviar `/ayuda` al bot | Responde con la lista de comandos disponibles | Pendiente de despliegue |
| BOT-05 | Generar una alerta FIM sin interactuar con el bot, mientras el proceso del bot interactivo está corriendo | El canal automático (`custom-telegram`) sigue notificando sin interferencia del bot interactivo, confirmando que ambos procesos coexisten (ver RF6) | Pendiente de despliegue conjunto |
| BOT-06 | Detener el proceso del bot interactivo y volver a generar una alerta FIM | La notificación automática (RF3) sigue funcionando de forma independiente | Pendiente |

## 6. Resumen de estado

| Frente | Casos definidos | Casos completados | Casos pendientes/en curso |
|---|---|---|---|
| FIM | 5 | 5 | 0 |
| SCA | 4 | 1 | 3 |
| SQLi/XSS | 6 | 0 | 6 (en ejecución) |
| Bot Telegram | 6 | 0 | 6 (pendiente de despliegue) |

Este resumen se mantiene deliberadamente honesto: los frentes SCA, SQLi/XSS
y bot de Telegram representan trabajo en curso del equipo, no evidencia ya
cerrada presentada como completa.
