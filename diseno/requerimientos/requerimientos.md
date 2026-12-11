# Requerimientos del proyecto

## Requerimientos funcionales (base, heredados de los laboratorios previos)

- RF1: Monitorear en tiempo real la integridad de archivos (FIM) en los agentes Linux y Windows.
- RF2: Correlacionar eventos de seguridad y generar alertas visibles en wazuh-dashboard.
- RF3: Notificar alertas relevantes de forma automática a un canal de Telegram.

## Requerimientos funcionales (ampliación solicitada por el docente)

- RF4: Simular ataques de inyección SQL y XSS contra los formularios de la aplicación web monitoreada y verificar su detección.
- RF5: Alcanzar paridad de verificación de configuración de seguridad (SCA) entre el agente Windows y los agentes Linux.
- RF6: Ampliar el bot de Telegram de un canal de alertas pasivo a un bot interactivo con comandos (estado de agentes, últimas alertas, cambios FIM), sin eliminar la notificación automática existente.

## Requerimientos no funcionales

- RNF1: La red de laboratorio debe permanecer aislada de la red del equipo anfitrión (host-only).
- RNF2: El servidor SIEM debe sostener la carga de arranque del indexador sin bloqueos del sistema operativo invitado.
- RNF3: Toda simulación de ataque debe ejecutarse únicamente contra la infraestructura propia del laboratorio (ATACANTE-POC → agentes del mismo laboratorio), nunca contra sistemas externos.

## Trazabilidad

| Requerimiento | Evidencia |
|---|---|
| RF1, RF2, RF3 | `implementacion/evidencias/`, `investigacion/informe.pdf` (Anexo A) |
| RF4 | `diseno/plan_pruebas/` (plan SQLi/XSS) |
| RF5 | `diseno/plan_pruebas/` (plan SCA) |
| RF6 | `implementacion/codigo/` |
