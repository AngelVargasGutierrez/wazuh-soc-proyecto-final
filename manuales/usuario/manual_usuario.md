# Manual de usuario

## Acceso al dashboard

1. Abrir `https://172.30.105.150` en el navegador (certificado autofirmado: aceptar la excepción).
2. Iniciar sesión con el usuario `admin` y la clave entregada por el administrador del laboratorio.
3. En el menú lateral: **Security events** para ver alertas, **Integrity monitoring** para ver cambios de archivos, **Agents** para ver el estado de cada máquina.

## Consultar el estado de los agentes

- Desde el dashboard: módulo **Agents**.
- Desde el bot de Telegram: comando `/estado`.

## Consultar alertas recientes

- Desde el dashboard: módulo **Security events**, filtrando por nivel o por agente.
- Desde el bot de Telegram: comando `/alertas`.

## Recibir notificaciones automáticas

No se requiere ninguna acción: toda alerta que supere el nivel configurado
llega automáticamente al chat de Telegram del equipo, sin necesidad de
escribir ningún comando.

## Comandos del bot de Telegram

| Comando | Qué hace |
|---|---|
| `/estado` | Lista los agentes y si están conectados |
| `/alertas` | Muestra las últimas alertas registradas |
| `/ayuda` | Muestra la lista de comandos disponibles |

## ¿Qué hacer ante una alerta?

1. Revisar el detalle de la alerta en el dashboard (regla, agente, nivel, descripción).
2. Si es un hallazgo de integridad de archivos (FIM), verificar si el cambio fue autorizado.
3. Si es un hallazgo de ataque web (inyección SQL / XSS), revisar el log del servidor web/aplicación correspondiente y documentar el incidente.
