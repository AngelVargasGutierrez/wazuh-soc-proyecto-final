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

## 4. Pruebas de inyección SQL y XSS (completadas)

La aplicación realmente desplegada en `CLIENTE2-LINUX-WEB` (172.30.105.152)
es una lista de tareas en PHP + MariaDB (`/var/www/html/index.php`), **no**
el formulario de login genérico asumido en una versión anterior de este
plan. Su código usa **sentencias preparadas** (`mysqli::prepare` +
`bind_param`) para las tres operaciones (`INSERT`, `UPDATE`, `DELETE`) y
**`htmlspecialchars()`** al renderizar cada tarea. Antes de ejecutar los
payloads se revisó el código fuente para no describir una vulnerabilidad
que no existe en el sistema real del laboratorio.

| Caso | Payload de prueba | Vector | Resultado observado | Regla Wazuh |
|---|---|---|---|---|
| SQLi-01 | `id=1' OR '1'='1` | Parámetro GET (`/?id=...`) | Request registrada en `access.log`; **no generó alerta** con el ruleset por defecto | Ninguna regla de nivel de alerta coincidió |
| SQLi-02 | `search=1' UNION SELECT NULL,NULL-- -` | Parámetro GET (`/?search=...`) | **Alerta generada**: "A web attack returned code 200 (success)" | `31106` (grupos `web`, `accesslog`, `attack`) |
| SQLi-03 | `id=1; DROP TABLE usuarios--` (nunca contra datos reales) | Parámetro GET (`/?id=...`) | Request registrada; **no generó alerta** con el ruleset por defecto | Ninguna regla de nivel de alerta coincidió |
| XSS-01 | `comentario=<script>alert(1)</script>` | Parámetro GET reflejado en el log de acceso | **Alerta generada**: "A web attack returned code 200 (success)" | `31106` (grupos `web`, `accesslog`, `attack`) |
| XSS-02 | `titulo=<img src=x onerror=alert(1)>` | Campo real del formulario (POST, tarea almacenada) | Payload **persistido pero neutralizado**: se guarda y se muestra como `&lt;img src=x onerror=alert(1)&gt;` (texto literal, no se ejecuta) | No aplica — el cuerpo POST no se registra en `access.log`; el saneamiento ocurre en la aplicación, no en Wazuh |
| XSS-03 | `q="><svg onload=alert(1)>` | Parámetro GET | Request registrada; **no generó alerta** con el ruleset por defecto | Ninguna regla de nivel de alerta coincidió |

**Procedimiento de ejecución:** cada payload se envió desde el host de
laboratorio hacia `CLIENTE2-LINUX-WEB` por HTTP (simulando lo que el equipo
ejecuta normalmente por SSH/MobaXterm desde `ATACANTE-POC`,
172.30.105.151), y los resultados se verificaron consultando directamente
el índice `wazuh-alerts-*` del indexer (`https://localhost:9200`) filtrado
por agente y ventana de tiempo.

**Hallazgo honesto:** de los 5 vectores enviados por URL, el ruleset web
por defecto de Wazuh (decoder `apache` + reglas `0310-web_rules.xml`) solo
generó alerta para 2 de ellos (`UNION SELECT` y `<script>`); los otros 3
patrones (`' OR '1'='1`, `DROP TABLE`, `onload=`) quedaron registrados en
`access.log` pero **no** dispararon ninguna regla de nivel de alerta con la
configuración por defecto — una brecha de cobertura real y documentada, no
asumida. Por otro lado, la propia aplicación demostró ser efectivamente
segura contra la inyección SQL (sentencias preparadas) y el XSS almacenado
(`htmlspecialchars`), independientemente de lo que Wazuh detecte a nivel de
log: la detección por firma y la codificación segura de la aplicación son
mecanismos de defensa complementarios, y este laboratorio deja evidencia de
que uno no sustituye al otro.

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
| SQLi/XSS | 6 | 6 | 0 |
| Bot Telegram | 6 | 0 | 6 (pendiente de despliegue) |

Este resumen se mantiene deliberadamente honesto: "completado" en SQLi/XSS
significa que los 6 casos se ejecutaron y se verificó su resultado real
(detectado o no detectado por Wazuh), no que los 6 hayan disparado una
alerta — de hecho, 3 de los 6 no la dispararon, y eso queda documentado
como hallazgo, no oculto. Los frentes SCA y bot de Telegram siguen
representando trabajo en curso del equipo.
