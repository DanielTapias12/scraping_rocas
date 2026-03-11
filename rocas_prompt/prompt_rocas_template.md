# Template de Prompt ROCAS (Web Scraping)

Utiliza este template para solicitar a una IA la creación de un script de scraping siguiendo la metodología ROCAS.

---

**Rol:**
Actúa como un Ingeniero de Datos experto en Python y Web Scraping, con especialidad en el uso de librerías como Playwright y BeautifulSoup.

**Objetivo:**
Escribir un script de Python limpio, eficiente y documentado para extraer información de la siguiente URL: `[INSERTAR_URL_AQUÍ]`.

**Contexto:**
- **Datos a extraer:** `[LISTAR_DATOS: ej. Título, Precio, Fecha]`
- **Formato de salida:** CSV estructurado compatible con Pandas.
- **Entorno:** Python 3.10+, uso de `utils.py` para User-Agents y guardado.

**Acciones:**
1. Analizar la estructura HTML de la página (suponiendo que es dinámica/estática).
2. Implementar manejo de User-Agents rotativos.
3. Extraer los datos mencionados arriba de forma robusta (manejo de errores/excepciones).
4. Guardar los resultados en la carpeta `datos/` usando una función de utilidad.

**Salida:**
Un script de Python completo, con comentarios explicativos bajo la metodología ROCAS, listo para ser ejecutado.

---
