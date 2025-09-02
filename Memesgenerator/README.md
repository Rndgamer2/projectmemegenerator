🌍 Memes Climáticos – Generador Interactivo
🎯 Objetivo del proyecto

Este proyecto busca concienciar sobre el cambio climático usando memes, combinando imágenes impactantes con textos adaptativos y emojis. Los memes pueden ser aleatorios, personalizados o múltiples a la vez, permitiendo que cualquier usuario participe en la difusión de mensajes sobre sostenibilidad.

🛠 Desarrollo y avances

Se comenzó descargando plantillas desde Internet y generando memes básicos. Surgieron problemas con el texto y los emojis, que no se veían correctamente. Para solucionarlo, se implementó textbbox de Pillow y se utilizó la fuente seguiemj.ttf, que soporta emojis, además de ajustar automáticamente el tamaño, la posición y los saltos de línea del texto.

🚀 Funcionalidades finales

Memes aleatorios con textos y emojis según la plantilla.

Memes personalizados donde el usuario elige plantilla y texto.

Generación múltiple de memes en una sola ejecución.

Texto adaptativo centrado y márgenes automáticos.

Plantillas descargadas automáticamente si no existen localmente.

Nombres únicos para cada meme generado, evitando sobrescritura y facilitando la identificación.

📂 Estructura del proyecto

plantillas/: imágenes descargadas automáticamente.

memes_generados/: memes creados por el sistema.

main.py: script interactivo.

README.md: este archivo.

💡 Conclusión

Este proyecto combina creatividad, humor y conciencia ambiental, haciendo que los mensajes sobre cambio climático sean atractivos y fáciles de compartir. Con emojis visibles, textos adaptativos y opciones interactivas, cualquier usuario puede difundir ideas para cuidar el planeta de manera divertida y efectiva.