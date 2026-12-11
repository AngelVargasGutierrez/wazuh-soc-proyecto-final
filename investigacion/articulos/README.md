# Artículos y fuentes revisadas

Ver el detalle completo de cada fuente (autor, año, tipo, hallazgo y relación
con el proyecto) en `../matriz_revision.xlsx`. Esta carpeta contiene **80
fuentes** reales y verificables, organizadas en 10 ejes temáticos ligados al
proyecto SOC con Wazuh.

> **Nota sobre el alcance de esta búsqueda.** Ninguna de las 80 fuentes es
> inventada: cada una fue localizada mediante búsquedas reales (arXiv,
> repositorios institucionales, CEUR-WS, NIST, OWASP, SpringerOpen, etc.) y
> verificada antes de incluirla. Las 80 tienen copia PDF local en esta carpeta
> (`Fuente_01.pdf` … `Fuente_80.pdf`, numeradas según la fila de la matriz):
> las fuentes 1–8 (documentación web oficial de Wazuh, OWASP, MITRE, Telegram,
> VirtualBox, kernel Linux y Debian) se guardaron como PDF mediante impresión
> headless de la página (Microsoft Edge `--print-to-pdf`), dado que no ofrecen
> un PDF descargable propio; las fuentes 9–80 son artículos, tesis e informes
> técnicos descargados directamente de su fuente original. Donde no fue
> posible confirmar los autores en los metadatos del PDF, la matriz lo indica
> explícitamente ("autores no especificados en metadatos") en vez de atribuir
> una autoría no verificada.

## Fuentes 1–8: documentación oficial (PDF generado por impresión de la página)

1. Wazuh Inc. (2026). *Wazuh documentation (v4.14)*. https://documentation.wazuh.com/
2. OWASP Foundation. (2021). *OWASP Top 10:2021 – A03 Injection*. https://owasp.org/Top10/A03_2021-Injection/
3. MITRE Corporation. (2026). *CWE-89: Improper Neutralization of Special Elements used in an SQL Command*. https://cwe.mitre.org/data/definitions/89.html
4. MITRE Corporation. (2026). *CWE-79: Improper Neutralization of Input During Web Page Generation*. https://cwe.mitre.org/data/definitions/79.html
5. Telegram. (2026). *Telegram Bot API documentation*. https://core.telegram.org/bots/api
6. Oracle Corporation. (2026). *VirtualBox user manual (v7.x)*. https://www.virtualbox.org/manual/
7. The Linux Kernel Documentation. (2026). *RCU concepts*. https://docs.kernel.org/RCU/
8. Debian Project. (2026). *Debian 13 "trixie" release documentation*. https://www.debian.org/releases/trixie/

## Fuentes 9–80: artículos, tesis, informes técnicos y estándares (con PDF)

Agrupadas por eje temático (el número entre paréntesis es la fila de la
matriz y el nombre de archivo `Fuente_NN.pdf`):

- **Inyección SQL (9–15):** surveys de SQLi (arXiv:1203.3324, arXiv:1605.02796,
  IITIS, journals.pan.pl, KoreaScience) y dos papers de evasión de WAF
  (WAFFLED arXiv:2503.10846, AdvSQLi arXiv:2401.02615).
- **Cross-Site Scripting (16–20):** survey de 22 años de XSS (arXiv:2205.08425),
  survey clásico de Garcia-Alfaro y Navarro-Arribas (arXiv:0905.4850),
  algoXSSF (arXiv:2402.01012), arXiv:0908.4188 y evaluación de herramientas de
  detección de XSS (CEUR-WS Vol. 3488).
- **IDS/IPS y Machine Learning (21–34):** surveys de IDS con deep learning
  (arXiv:2504.07839), datasets de IDS (arXiv:2506.02438), IDS en ICS
  (arXiv:2202.11917), Khraisat et al. 2019 (SpringerOpen), survey de HIDS con
  datos de host (Bridges et al., arXiv:1805.06070), NLP en HIDS
  (arXiv:2201.08066), survey general de IDS (arXiv:1708.07174), seguridad de
  io_uring (RingGuard, io_uring para DBMS), detección de ataques web en SIEM
  open source enriquecida con MITRE ATT&CK (arXiv:2605.13337), taxonomía de
  algoritmos de correlación de alertas (arXiv:1811.00921), GraphWeaver
  (arXiv:2406.01842) e IDS híbrido reglas+ML (arXiv:1411.3089).
- **Bots conversacionales (35–36):** estudio empírico de bots en desarrollo de
  software (arXiv:2005.13969) y chatbot para gestión de incidentes
  (arXiv:2201.08167).
- **Virtualización y estabilidad del kernel (37–42):** rendimiento de Xen,
  Linpack/CloudSim sobre VMM, reproducibilidad en HPC (KVM vs. VirtualBox),
  benchmark multi-hipervisor, informe ICL-UTK y tesis doctoral de KU Leuven
  sobre multithreading en la nube.
- **SCA / cumplimiento de configuración (43–47):** Scapolite (arXiv:2209.08824),
  implementación automatizada de guías de hardening Windows
  (arXiv:2209.08936), cumplimiento continuo de seguridad (arXiv:2407.21494),
  detección de vulnerabilidades de configuración web (arXiv:1206.6757) y
  gestión centralizada de configuración de red (CEUR-WS Vol. 4281).
- **OWASP Top 10 / pentesting / escaneo de vulnerabilidades (48–57):**
  arXiv:2012.09960, metodología de pentesting IJNSA 2011, caso de estudio
  CEUR-WS Vol. 3373, guía EC-Council 2023, tesis de la Universidad de Ottawa,
  OWASP Testing Guide v4, revisión de generación automática de exploits
  (arXiv:2502.04953), escáneres de vulnerabilidades (arXiv:1403.6955),
  Calcium Vulnerability Scanner (arXiv:1911.00950) y ciberdefensa autónoma
  (arXiv:2012.04405).
- **Análisis de logs y monitoreo (58–64):** deep learning para anomalías en
  logs (arXiv:2207.03820), LLM para análisis de logs (arXiv:2502.00677),
  survey de análisis de logs para confiabilidad (arXiv:2009.07237), mapeo de
  monitoreo basado en logs (arXiv:1912.05878), conciencia situacional de
  amenazas (arXiv:2110.15747), póster de Bowie State University sobre
  herramientas de monitoreo de red, y ponencia ECCWS sobre SIEM/Wazuh.
- **SOC, SOAR y DevSecOps (65–74):** tesis del Politecnico di Torino sobre
  respuesta a incidentes con IA en un SOC, revisión multivocal de SOAR
  (arXiv:2002.09190), pruebas de seguridad adaptativas con IA
  (arXiv:2604.27000), CI/CD seguro en la nube (arXiv:2506.08055), adopción de
  DevSecOps (arXiv:2103.08266), integración de herramientas de seguridad en
  DevOps (arXiv:2107.02096) y cuatro fuentes sobre seguridad de contenedores
  (arXiv:2111.11475, arXiv:2512.11940, arXiv:2008.04814, arXiv:2506.02043).
- **Inteligencia de amenazas / CTI (75–77):** NLP para CTI (arXiv:2311.08807),
  CTI para IoT (arXiv:2406.13543) y playbooks de ciberseguridad con STIX 2.1
  (arXiv:2203.04136).
- **Estándares NIST de cumplimiento y monitoreo (78–80):** NIST SP 800-53
  Rev. 5, NIST SP 800-137 (ISCM) y NIST SP 800-92 (gestión de logs).

Todas las referencias completas, en formato APA 7, están en la columna
"Autor(es) / Año / Título" de `../matriz_revision.xlsx`.
