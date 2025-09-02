import os
import requests
from PIL import Image, ImageDraw, ImageFont
import random
import time

# --- Carpetas ---
CARPETA_PLANTILLAS = "plantillas"
CARPETA_MEMES = "memes_generados"
os.makedirs(CARPETA_PLANTILLAS, exist_ok=True)
os.makedirs(CARPETA_MEMES, exist_ok=True)

# --- URLs de plantillas ---
PLANTILLAS_URL = {
    "vacas": "https://i.imgflip.com/1ur9b0.jpg",
    "efecto_invernadero": "https://i.imgflip.com/4t0m5.jpg",
    "negacionistas": "https://i.imgflip.com/1ihzfe.jpg",
    "energia": "https://i.imgflip.com/30b1gx.jpg",
    "plasticos": "https://i.imgflip.com/26am.jpg"
}

# --- Textos aleatorios ---
TEXTOS_ALEATORIOS = {
    "vacas": [
        ("Cuando me dicen que las vacas no afectan al clima", "La vaca tirándose un pedo que calienta más que tu calefacción"),
        ("Vacaciones en la granja", "Pero la granja también calienta el planeta"),
        ("Comiendo hamburguesas feliz", "Mientras el planeta se derrite")
    ],
    "efecto_invernadero": [
        ("Efecto invernadero natural", "Efecto invernadero actual: 7 abrigos en verano"),
        ("El planeta atrapando calor", "Nosotros también atrapamos problemas"),
        ("Calor de verano", "Gracias al CO2")
    ],
    "negacionistas": [
        ("El planeta no se está calentando", "This is fine"),
        ("No creo en el cambio climático", "Pero sigo usando aire acondicionado"),
        ("¿Calor extremo?", "Nah, es solo el verano normal")
    ],
    "energia": [
        ("Gasolina en 2025", "El que se pasó a lo solar en 2025"),
        ("Plantas de energía", "Que no destruyan el planeta"),
        ("Energía renovable", "El futuro está aquí")
    ],
    "plasticos": [
        ("Cuando usas 3 bolsas plásticas para un solo pan", "Thanos: Imbécil"),
        ("Plástico en el océano", "Nuestros peces no opinan"),
        ("Botellas de plástico", "Acumulando como recuerdos del futuro")
    ]
}

# --- Emojis por plantilla ---
EMOJIS_PLANTILLAS = {
    "vacas": ["🐄", "💨", "🔥"],
    "efecto_invernadero": ["🌡️", "☀️", "🥵"],
    "negacionistas": ["😎", "🔥", "🤷‍♂️"],
    "energia": ["🔋", "⚡", "🌞"],
    "plasticos": ["🛍️", "🐠", "♻️"]
}

# --- Funciones ---
def descargar_plantilla(nombre, url):
    ruta = os.path.join(CARPETA_PLANTILLAS, f"{nombre}.jpg")
    if not os.path.isfile(ruta):
        print(f"⬇️ Descargando plantilla {nombre}...")
        r = requests.get(url)
        if r.status_code == 200:
            with open(ruta, "wb") as f:
                f.write(r.content)
            print(f"✅ {nombre} descargada.")
        else:
            print(f"❌ Error descargando {nombre}")
    return ruta

def ajustar_lineas(draw, texto, fuente, ancho_max):
    palabras = texto.split()
    lineas = []
    linea = ""
    for palabra in palabras:
        prueba = f"{linea} {palabra}".strip()
        bbox = draw.textbbox((0,0), prueba, font=fuente)
        w = bbox[2] - bbox[0]
        if w <= ancho_max:
            linea = prueba
        else:
            if linea:
                lineas.append(linea)
            linea = palabra
    if linea:
        lineas.append(linea)
    return lineas

def agregar_emojis(texto, plantilla):
    if plantilla in EMOJIS_PLANTILLAS:
        emoji = random.choice(EMOJIS_PLANTILLAS[plantilla])
        return f"{texto} {emoji}"
    return texto

def crear_meme(plantilla_path, texto_arriba, texto_abajo, salida):
    img = Image.open(plantilla_path)
    draw = ImageDraw.Draw(img)
    ancho, alto = img.size

    tam_fuente = max(20, int(ancho * 0.05))
    fuente = ImageFont.truetype("seguiemj.ttf", tam_fuente)

    margen = int(ancho * 0.05)
    ancho_max = ancho - 2 * margen

    # Texto arriba
    lineas_arriba = ajustar_lineas(draw, texto_arriba, fuente, ancho_max)
    y = margen
    for linea in lineas_arriba:
        bbox = draw.textbbox((0,0), linea, font=fuente)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        draw.text(((ancho - w)/2, y), linea, font=fuente,
                  fill="white", stroke_width=2, stroke_fill="black")
        y += h + 5

    # Texto abajo
    lineas_abajo = ajustar_lineas(draw, texto_abajo, fuente, ancho_max)
    h_total = sum([draw.textbbox((0,0), l, font=fuente)[3] - draw.textbbox((0,0), l, font=fuente)[1] + 5 for l in lineas_abajo])
    y = alto - h_total - margen
    for linea in lineas_abajo:
        bbox = draw.textbbox((0,0), linea, font=fuente)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        draw.text(((ancho - w)/2, y), linea, font=fuente,
                  fill="white", stroke_width=2, stroke_fill="black")
        y += h + 5

    img.save(salida)
    print(f"✅ Meme generado: {salida}")

def elegir_plantilla(nombre):
    ruta_descargada = os.path.join(CARPETA_PLANTILLAS, f"{nombre}.jpg")
    if os.path.isfile(ruta_descargada):
        return ruta_descargada
    elif nombre in PLANTILLAS_URL:
        return descargar_plantilla(nombre, PLANTILLAS_URL[nombre])
    else:
        raise FileNotFoundError(f"No se encontró la plantilla {nombre}")

def generar_nombre_unico(base):
    timestamp = int(time.time() * 1000)
    numero_aleatorio = random.randint(100, 999)
    return f"{base}_{numero_aleatorio}_{timestamp}.jpg"

# --- Menú interactivo ---
def menu():
    print("\n🎯 Generador de memes climáticos")
    print("1️⃣ Generar meme aleatorio")
    print("2️⃣ Crear tu propio meme")
    print("3️⃣ Generar múltiples memes aleatorios")
    print("0️⃣ Salir")
    return input("Elige una opción: ").strip()

def generar_meme_aleatorio():
    plantilla = random.choice(list(PLANTILLAS_URL.keys()))
    texto_arriba, texto_abajo = random.choice(TEXTOS_ALEATORIOS[plantilla])
    texto_arriba = agregar_emojis(texto_arriba, plantilla)
    texto_abajo = agregar_emojis(texto_abajo, plantilla)
    plantilla_path = elegir_plantilla(plantilla)
    salida = os.path.join(CARPETA_MEMES, generar_nombre_unico(plantilla))
    crear_meme(plantilla_path, texto_arriba, texto_abajo, salida)

def generar_multiples_memes():
    cantidad = input("¿Cuántos memes quieres generar? ").strip()
    if not cantidad.isdigit() or int(cantidad) < 1:
        print("Número no válido")
        return
    cantidad = int(cantidad)
    for _ in range(cantidad):
        plantilla = random.choice(list(PLANTILLAS_URL.keys()))
        texto_arriba, texto_abajo = random.choice(TEXTOS_ALEATORIOS[plantilla])
        texto_arriba = agregar_emojis(texto_arriba, plantilla)
        texto_abajo = agregar_emojis(texto_abajo, plantilla)
        plantilla_path = elegir_plantilla(plantilla)
        salida = os.path.join(CARPETA_MEMES, generar_nombre_unico(plantilla))
        crear_meme(plantilla_path, texto_arriba, texto_abajo, salida)

def crear_meme_usuario():
    print("Plantillas disponibles:")
    for p in PLANTILLAS_URL.keys():
        print(f"- {p}")
    plantilla = input("Elige la plantilla: ").strip()
    print("Sugerencia de emojis:", " ".join(EMOJIS_PLANTILLAS.get(plantilla, [])))
    texto_arriba = input("Texto arriba: ").strip()
    texto_abajo = input("Texto abajo: ").strip()
    plantilla_path = elegir_plantilla(plantilla)
    salida = os.path.join(CARPETA_MEMES, generar_nombre_unico(plantilla))
    crear_meme(plantilla_path, texto_arriba, texto_abajo, salida)

# --- Bucle principal ---
while True:
    opcion = menu()
    if opcion == "1":
        generar_meme_aleatorio()
    elif opcion == "2":
        crear_meme_usuario()
    elif opcion == "3":
        generar_multiples_memes()
    elif opcion == "0":
        print("¡Hasta la próxima!")
        break
    else:
        print("Opción no válida.")
