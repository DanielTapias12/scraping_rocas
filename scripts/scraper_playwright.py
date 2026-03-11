import asyncio
from playwright.async_api import async_playwright, ElementHandle
from typing import List
import random
from utils import USER_AGENTS, guardar_en_csv

async def extraer_datos_kaggle():
    # Iniciar Playwright
    async with async_playwright() as p:
        # Seleccionar un User-Agent al azar
        user_agent_aleatorio = random.choice(USER_AGENTS)
        
        # Lanzar el navegador (headless=False para poder ver qué hace el bot durante la prueba)
        browser = await p.chromium.launch(headless=False)
        
        # Crear un contexto con nuestro User-Agent para simular ser un humano legítimo
        context = await browser.new_context(user_agent=user_agent_aleatorio)
        page = await context.new_page()
        
        url = "https://www.kaggle.com/datasets/amar5693/student-performance-dataset"
        print(f"Navegando a la URL: {url}...")
        
        # Navegar a la página y esperar a que el estado de la red esté inactivo
        await page.goto(url, wait_until="networkidle")
        
        # Esperar a que el contenedor de la tabla de datos cargue en el DOM
        try:
            print("Esperando la tabla de datos...")
            # Selector para el contenedor de previsualización de archivos en Kaggle
            await page.wait_for_selector("table", timeout=20000)
        except Exception as e:
            print("Kaggle no cargó la tabla en el tiempo esperado. Podría requerir login.")
            print(f"Detalle del error: {e}")
            await browser.close()
            return

        print("Página cargada. Extrayendo filas de la vista previa...")
        
        # Encontramos todas las filas de la tabla
        filas_html = await page.query_selector_all("tr")
        
        datos_extraidos = []
        
        # Iterar sobre las filas saltando el encabezado (índice 0)
        for fila in filas_html[1:]:
            celdas: list["ElementHandle"] = await fila.query_selector_all("td")
            
            if len(celdas) >= 6:
                age = await celdas[0].inner_text()
                
                # Verificamos si la primera columna (Age) puede convertirse a entero
                try:
                    int(age.strip())
                except ValueError:
                    continue  # Saltar filas inválidas
                    
                study_hours = await celdas[1].inner_text()
                screen_time = await celdas[2].inner_text()
                sleep_hours = await celdas[3].inner_text()
                part_time_job = await celdas[4].inner_text()
                exam_score = await celdas[5].inner_text()
                
                datos_extraidos.append({
                    "Age": age.strip(),
                    "Study Hours": study_hours.strip(),
                    "Total Screen Time": screen_time.strip(),
                    "Sleep Hours": sleep_hours.strip(),
                    "Part-Time Job": part_time_job.strip(),
                    "Exam Score": exam_score.strip()
                })
        
        await browser.close()
        
        # Llamar a la función para guardar el CSV (ahora importada de utils)
        guardar_en_csv(datos_extraidos, "student_performance_dataset_scraped.csv")

if __name__ == "__main__":
    asyncio.run(extraer_datos_kaggle())
