# Arquitectura de la solución

## Componentes

- **SIEM-WAZUH-POC** (172.30.105.150): wazuh-manager, wazuh-indexer (OpenSearch), wazuh-dashboard. Integración personalizada con Telegram (`/var/ossec/integrations/custom-telegram`).
- **CLIENTE2-LINUX-WEB** (172.30.105.152): agente Linux, aplicación web monitoreada (superficie de pruebas SQLi/XSS).
- **CLIENTE3-LINUX-ENDPOINT** (172.30.105.153): agente Linux, endpoint genérico (FIM, SCA por defecto).
- **IIS — Windows Server** (172.30.105.154): agente Windows, IIS + SQL Server (base `labiis`, sitio `Sitio3-DB`).
- **ATACANTE-POC** (172.30.105.151): estación de pruebas de ataque, origen de la simulación SQLi/XSS.

## Red

Red host-only de VirtualBox `172.30.105.0/24`, aislada del resto de la red del
equipo anfitrión. Cada agente reporta al manager por 1514/TCP (eventos) y
1515/TCP (registro); el dashboard se expone por HTTPS (443).

## Flujo de datos

1. Agente detecta evento (cambio de archivo, fallo de login, patrón de ataque en logs web) → lo envía al manager.
2. wazuh-manager decodifica y correlaciona contra reglas → genera alerta.
3. wazuh-indexer almacena el evento/alerta; wazuh-dashboard lo visualiza.
4. Si la alerta supera el nivel configurado, `custom-telegram` la reenvía al chat de Telegram del equipo.

Ver diagrama de red en `../diagramas/`.
