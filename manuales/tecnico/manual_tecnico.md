# Manual técnico / de despliegue

## 1. Requisitos

- VirtualBox 7.x sobre el equipo anfitrión.
- Imagen Debian 13 (trixie) cloud AMD64 para el servidor SIEM.
- Imágenes Linux (Debian/Ubuntu) para los agentes CLIENTE2 y CLIENTE3.
- Windows Server con IIS y SQL Server para el agente Windows.
- Red host-only de VirtualBox configurada como `172.30.105.0/24`.

## 2. Despliegue del servidor SIEM

1. Crear la VM `SIEM-WAZUH-POC` con al menos 6 GB de RAM y 4 vCPU.
2. Habilitar el reloj de hardware HPET: `VBoxManage modifyvm SIEM-WAZUH-POC --hpet on`.
3. Instalar Wazuh 4.14.10 (manager + indexer + dashboard) siguiendo la guía oficial de instalación "todo en uno".
4. Aplicar el script `implementacion/scripts/fix_estabilidad_siem.sh` (deshabilita `io_uring` y la consola serie) y reiniciar. Ver justificación técnica en el Anexo A del informe.
5. Verificar servicios: `systemctl is-active wazuh-manager wazuh-indexer wazuh-dashboard sshd`.

## 3. Registro de agentes

1. En el manager: `/var/ossec/bin/manage_agents` (o la API) para generar la clave de cada agente.
2. En cada agente (Linux/Windows): instalar el paquete `wazuh-agent`, configurar `<address>172.30.105.150</address>` en `ossec.conf`, importar la clave y arrancar el servicio.
3. Verificar en el manager: `/var/ossec/bin/agent_control -l` — todos los agentes deben figurar `Active`.

## 4. Configuración de FIM y SCA

- Aplicar el bloque `<syscheck>` de `implementacion/configuraciones/ossec_fim_sca_ejemplo.conf` en cada agente, ajustando los directorios según el sistema.
- En el agente Windows, añadir además el bloque `<sca>` del mismo archivo para igualar la cobertura de los agentes Linux (que lo traen activo por defecto).

## 5. Integración con Telegram

1. Crear un bot con [@BotFather](https://core.telegram.org/bots#botfather) y obtener el token.
2. Configurar la integración `custom-telegram` en `ossec.conf` del manager (nivel mínimo de alerta, API key como variable de entorno, nunca en texto plano en el repositorio).
3. (Ampliación) Desplegar `implementacion/codigo/telegram_bot_interactivo.py` como servicio systemd independiente, con su propio `TELEGRAM_BOT_TOKEN`.

## 6. Verificación de red

```
ip -brief a          # confirmar eth0 = 172.30.105.150/24
agent_control -l      # confirmar los 3 agentes Active
```

## 7. Solución de problemas conocidos

Ver Anexo A del informe principal: diagnóstico completo de los bloqueos del
kernel (`rcu_preempt self-detected stall`, NMI watchdog) observados durante
el arranque del indexador bajo VirtualBox, y su remediación (RAM, vCPU,
HPET, `io_uring_disabled=1`, eliminación de la consola serie).
