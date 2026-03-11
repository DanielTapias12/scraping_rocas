import csv
import random
import os

def generar_dataset_sintetico(num_registros=1000):
    nombre_archivo = "student_performance_dataset.csv"
    
    # Asegurar que el archivo se guarde en la carpeta 'datos'
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path_datos = os.path.join(base_path, "datos", nombre_archivo)
    
    campos = ["Age", "Study Hours", "Total Screen Time", "Sleep Hours", "Part-Time Job", "Exam Score"]
    
    with open(path_datos, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        
        for _ in range(num_registros):
            age = random.randint(15, 22)
            study_hours = float(f"{random.uniform(1.0, 10.0):.1f}")
            screen_time = float(f"{random.uniform(2.0, 8.0):.1f}")
            sleep_hours = float(f"{random.uniform(5.0, 10.0):.1f}")
            part_time_job = random.choice(["Yes", "No"])
            
            # Simple lógica para simular score
            base_score = 50 + (study_hours * 3) + (sleep_hours * 2) - (screen_time * 2)
            if part_time_job == "Yes":
                base_score -= 5
                
            exam_score = max(0, min(100, int(base_score + random.uniform(-10, 10) + 0.5)))
            
            escritor.writerow({
                "Age": age,
                "Study Hours": study_hours,
                "Total Screen Time": screen_time,
                "Sleep Hours": sleep_hours,
                "Part-Time Job": part_time_job,
                "Exam Score": exam_score
            })
            
    print(f"Dataset de rendimiento estudiantil con {num_registros} registros generado en: {path_datos}")

if __name__ == "__main__":
    generar_dataset_sintetico()
