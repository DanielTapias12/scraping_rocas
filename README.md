# Dataset - Scraping con ROCAS 🚀

Este repositorio contiene la implementación del módulo de scraping y análisis de datos educativos siguiendo la metodología **ROCAS**. El objetivo principal es la extracción, limpieza y reporte de datos de rendimiento estudiantil.

## 🏗️ Estructura del Proyecto

El proyecto sigue la metodología **ROCAS** (Rutas, Objetos, Componentes, Acciones, Scripts):

-   **`datos/`**: Almacena los archivos CSV de entrada y salida (datos crudos, limpios y resultados).
-   **`scripts/`**: Contiene la lógica modularizada:
    -   `scraper_playwright.py`: Extracción automatizada de datos desde fuentes web.
    -   `limpieza_datos.py`: Procesamiento y normalización del dataset.
    -   `academic_report.py`: Generación de análisis estadísticos y visualización.
    -   `utils.py`: Funciones auxiliares reutilizables.
-   **`rocas_prompt/`**: Documentación de la ingeniería de prompts utilizada.

## 🛠️ Tecnologías Utilizadas

-   **Python 3.x**
-   **Pandas**: Manipulación de datos.
-   **Playwright**: Automatización de scraping.
-   **Tabulate**: Formateo de tablas en Markdown.

## 🚀 Cómo Empezar

### 1. Instalación de Dependencias
```bash
pip install -r requirements.txt
playwright install
```

### 2. Ejecutar el Flujo Completo
1. **Limpieza**: `python scripts/limpieza_datos.py`
2. **Reporte**: `python scripts/academic_report.py`

## 📊 Reportes Disponibles

El análisis detallado del rendimiento académico se encuentra en el archivo:
👉 [ANALISIS_RENDIMIENTO.md](./ANALISIS_RENDIMIENTO.md)

---
