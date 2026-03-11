import csv
import os

# 1. Lista de User-Agents para rotar y evitar bloqueos (Buenas prácticas)
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
]

def guardar_en_csv(datos, nombre_archivo="student_performance_dataset_scraped.csv"):
    """Guarda una lista de diccionarios en un archivo CSV estructurado en la carpeta datos."""
    if not datos:
        print("No hay datos para guardar.")
        return
        
    # Asegurar que el archivo se guarde en la carpeta 'datos'
    # Obtenemos la ruta absoluta de la carpeta datos (un nivel arriba de scripts/)
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path_datos = os.path.join(base_path, "datos", nombre_archivo)
    
    # Explicación de guardado: Definimos las columnas
    campos_csv = ["Age", "Study Hours", "Total Screen Time", "Sleep Hours", "Part-Time Job", "Exam Score"]
    
    with open(path_datos, mode="w", newline="", encoding="utf-8") as archivo_csv:
        escritor = csv.DictWriter(archivo_csv, fieldnames=campos_csv)
        escritor.writeheader()  
        escritor.writerows(datos) 
        
    print(f"¡Éxito! {len(datos)} registros han sido guardados en '{path_datos}'.")
