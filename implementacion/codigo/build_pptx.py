import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

DARK = RGBColor(0x15, 0x43, 0x60)
TEXT = RGBColor(0x22, 0x22, 0x22)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

def add_slide():
    return prs.slides.add_slide(blank)

def title_box(slide, text, size=32, top=0.4, color=DARK):
    box = slide.shapes.add_textbox(Inches(0.6), Inches(top), Inches(12.1), Inches(1.0))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = True
    p.font.color.rgb = color
    return box

def bullets(slide, items, top=1.5, size=20, width=12.1, left=0.7):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(5.5))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = "• " + item
        p.font.size = Pt(size)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)
    return box

def bg(slide, color=RGBColor(0xFF, 0xFF, 0xFF)):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color

# 1. Portada
s = add_slide(); bg(s)
t = s.shapes.add_textbox(Inches(0.8), Inches(2.3), Inches(11.7), Inches(2.2))
tf = t.text_frame; tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Implementación de un SOC con Wazuh"
p.font.size = Pt(40); p.font.bold = True; p.font.color.rgb = DARK
p2 = tf.add_paragraph()
p2.text = "Monitoreo, FIM, SCA, respuesta ante incidentes y simulación de ataques web"
p2.font.size = Pt(22); p2.font.color.rgb = TEXT
sub = s.shapes.add_textbox(Inches(0.8), Inches(5.0), Inches(11.7), Inches(1.5))
tf2 = sub.text_frame
for line, sz in [("Universidad Privada de Tacna — Escuela Profesional de Ingeniería de Sistemas", 16),
                  ("Curso: Seguridad de Tecnologías de Información", 16),
                  ("Vargas Gutiérrez, Angel José — Código 2020066922", 16)]:
    p = tf2.paragraphs[0] if line == "Universidad Privada de Tacna — Escuela Profesional de Ingeniería de Sistemas" else tf2.add_paragraph()
    p.text = line; p.font.size = Pt(sz); p.font.color.rgb = TEXT

# 2. Problema
s = add_slide(); bg(s); title_box(s, "El problema")
bullets(s, [
    "Los laboratorios previos verificaron FIM y alertamiento básico, pero de forma aislada por sistema operativo.",
    "El docente solicitó ampliar el proyecto: simular ataques reales (SQLi/XSS), igualar la verificación entre Windows y Linux, y convertir el canal de alertas en un bot interactivo.",
    "Sin estas ampliaciones, el SOC detecta cambios de archivos, pero no valida su capacidad de detectar ataques activos ni ofrece paridad real entre plataformas.",
])

# 3. Objetivos
s = add_slide(); bg(s); title_box(s, "Objetivos")
bullets(s, [
    "Desplegar y estabilizar un stack Wazuh completo (manager, indexer, dashboard).",
    "Verificar FIM en los 4 sistemas (manager + 3 agentes) bajo 5 criterios.",
    "Igualar la verificación SCA entre el agente Windows y los agentes Linux.",
    "Simular inyección SQL y XSS contra los formularios del laboratorio y validar su detección.",
    "Ampliar el bot de Telegram a un canal interactivo sin perder la alerta automática.",
])

# 4. Arquitectura
s = add_slide(); bg(s); title_box(s, "Arquitectura de la solución", size=28)
img_path = sys.argv[1]
s.shapes.add_picture(img_path, Inches(1.0), Inches(1.3), width=Inches(11.3))

# 5. FIM
s = add_slide(); bg(s); title_box(s, "Monitoreo de integridad de archivos (FIM)")
bullets(s, [
    "5 criterios verificados: tiempo real, escaneo programado, who-data, diff de contenido, correlación de alertas.",
    "Cobertura en los 4 sistemas: manager, CLIENTE2-LINUX-WEB, CLIENTE3-LINUX-ENDPOINT y el agente Windows (IIS).",
    "Estado: completado y verificado.",
])

# 6. SCA
s = add_slide(); bg(s); title_box(s, "Paridad SCA Windows–Linux")
bullets(s, [
    "Los agentes Linux traen políticas SCA activas por defecto.",
    "Se habilitó explícitamente el bloque <sca> en el agente Windows para igualar la cobertura.",
    "Estado: en verificación final de resultados.",
])

# 7. Ataques
s = add_slide(); bg(s); title_box(s, "Simulación de ataques web (SQLi / XSS)")
bullets(s, [
    "Payloads de inyección SQL (tautologías, UNION SELECT) contra formularios del laboratorio.",
    "Payloads de XSS reflejado y almacenado contra campos de entrada expuestos.",
    "Objetivo: validar que el intento quede registrado en los logs y Wazuh lo traduzca en una alerta correlacionada.",
    "Estado: plan de pruebas definido, ejecución en curso.",
])

# 8. Telegram
s = add_slide(); bg(s); title_box(s, "Bot interactivo de Telegram")
bullets(s, [
    "Comandos: /estado, /alertas, /fim, /ayuda, vía long polling.",
    "Se ejecuta como proceso independiente del envío automático de alertas (custom-telegram).",
    "Requisito explícito: el sistema debe seguir alertando automáticamente, sin que se presione ningún botón.",
    "Estado: borrador de diseño implementado, pendiente de despliegue en producción.",
])

# 9. Resultados / estabilidad
s = add_slide(); bg(s); title_box(s, "Hallazgo operativo: estabilidad del servidor")
bullets(s, [
    "El servidor SIEM sufrió bloqueos del kernel (rcu_preempt stall, NMI watchdog) al iniciar el indexador bajo VirtualBox.",
    "Diagnóstico: reloj de hardware inestable + consola serie lenta sobrecargada de logging.",
    "Remediación: RAM 6 GB, 4 vCPU, HPET, io_uring_disabled=1, eliminación de la consola serie.",
    "Resultado: arranque estable y reproducible, documentado en 48 figuras (Anexo A).",
])

# 10. Conclusiones
s = add_slide(); bg(s); title_box(s, "Conclusiones")
bullets(s, [
    "La paridad de monitoreo entre Windows y Linux requiere configuración explícita, no basta con los valores por defecto.",
    "La estabilidad de la infraestructura de laboratorio es un prerrequisito, no un detalle menor, para evaluar un SIEM.",
    "La detección de ataques web depende tanto de la instrumentación de logs como de la calidad de las reglas de correlación.",
    "Repositorio y sitio del proyecto: github.com/AngelVargasGutierrez/wazuh-soc-proyecto-final",
])

prs.save(sys.argv[2])
print("OK")
