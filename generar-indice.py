#!/usr/bin/env python3
"""Genera 0.0.Indice.md enlazando los capítulos «Tema …» de la raíz.

Uso: python3 generar-indice.py
El índice se regenera desde los ficheros reales; no editarlo a mano.
"""
import pathlib, re, urllib.parse

ROOT = pathlib.Path(__file__).parent
TEMAS = {
    0: "Tema 0 - Antes de empezar",
    1: "Tema 1 - Qué es Raspberry Pi",
    2: "Tema 2 - Características de Raspberry Pi",
    3: "Tema 3 - Instalación de Raspberry Pi",
    4: "Tema 4 - Uso de Raspberry Pi",
    5: "Tema 5 - Programación con Raspberry Pi",
    6: "Tema 6 - Electrónica con Raspberry Pi",
    7: "Tema 7 - Robótica con Raspberry Pi",
}
# Avisos que se muestran junto al enlace (duplicados y material en revisión,
# pendientes de decidir en la fase 2; no se mueve ningún fichero).
AVISOS = {
    "Tema 3.4.1 Disco SSD NO USAR.md": "⚠️ marcado NO USAR, vacío",
    "Tema 4.1.9 Detección de movimiento - NO USAR.md": "⚠️ marcado NO USAR",
    "Tema 4.2 Camara_dadi_27enero25.md": "versión alternativa de Cámara, pendiente de elegir la buena",
    "Tema 4.2 Camara_dadi_hoy.md": "versión alternativa de Cámara, pendiente de elegir la buena",
    "Tema 4.2.0 Camara.md": "versión alternativa de Cámara, pendiente de elegir la buena",
    "Tema 4.2.1 Camara_old.md": "versión antigua de Cámara",
    "Tema 4.3.4 Domotica Profesional_local.md": "versión alternativa, pendiente de elegir la buena",
    "Tema 4.4 retropie_old.md": "versión antigua",
    "Tema 4.6.3.plex.md": "vacío, pendiente de escribir",
    "Tema 4.8.1 Syncthing v2.md": "dictado sin editar, pendiente de redactar",
    "Tema 5.6.0 Camara y python OLD NO USAR.md": "⚠️ marcado OLD NO USAR",
    "Tema 1.1.3 Raspberry en los medios.md": "vacío, pendiente de escribir",
}

def clave(nombre):
    """Orden de lectura: Portada, Objetivos, capítulos numerados, Ejercicio, Atribución."""
    resto = re.sub(r"^Tema \d+\s*", "", nombre[:-3])
    if resto == "Portada":
        return (0, [])
    if resto == "- Objetivos":
        return (1, [])
    if resto == "- Ejercicio":
        return (8, [])
    if "Atribucion" in resto:
        return (9, [])
    nums = [int(n) for n in re.findall(r"\d+", resto.split(" ")[0])]
    return (2, nums + [0] * (4 - len(nums)))

def titulo(nombre):
    t = re.sub(r"^Tema [\d.]+\s*-?\s*", "", nombre[:-3])
    return t.replace("_", " ").strip() or nombre[:-3]

def enlace(nombre):
    return "./" + urllib.parse.quote(nombre)

def main():
    capitulos = sorted(
        (p.name for p in ROOT.glob("Tema *.md")),
        key=lambda n: (int(n.split()[1].split(".")[0]), clave(n), n),
    )
    lineas = [
        "# Crea tus proyectos con Raspberry Pi — Índice",
        "",
        "Curso de Raspberry Pi de Jose Antonio Vacas "
        "([@javacasm](https://github.com/javacasm)), compartido con licencia "
        "[CC BY-SA 4.0](./LICENSE.md). Índice generado con "
        "`generar-indice.py` desde los ficheros del repositorio: "
        f"{len(capitulos)} capítulos.",
        "",
        "Material de apoyo: [Glosario](./Glosario.md) · "
        "[Temario 4ed](./Temario%204ed.md)",
        "",
    ]
    tema_actual = None
    for nombre in capitulos:
        tema = int(nombre.split()[1].split(".")[0])
        if tema != tema_actual:
            tema_actual = tema
            lineas += ["", f"## {TEMAS[tema]}", ""]
        aviso = f" — *{AVISOS[nombre]}*" if nombre in AVISOS else ""
        lineas.append(f"- [{titulo(nombre)}]({enlace(nombre)}){aviso}")
    lineas += [
        "",
        "---",
        "",
        "El material de trabajo (`TODO.md`, `mirar/`, "
        "`Revisar Curso Raspberry/`) no forma parte del índice del curso.",
        "",
    ]
    (ROOT / "0.0.Indice.md").write_text("\n".join(lineas), encoding="utf-8")
    print(f"Índice generado: {len(capitulos)} capítulos")

if __name__ == "__main__":
    main()
