import pandas as pd
import os

def generate_report():
    # Caminos de archivos
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(current_dir, "..", "datos", "student_performance_dataset_cleaned.csv")
    
    if not os.path.exists(data_path):
        print(f"Error: No se encontró el archivo en {data_path}")
        return

    print(f"Cargando datos desde: {data_path}...")
    # Cargar datos
    df = pd.read_csv(data_path)
    print(f"Datos cargados: {len(df)} registros encontrados.")
    
    print("\n" + "="*50)
    print("REPORTE GENERAL DE RENDIMIENTO ACADÉMICO")
    print("="*50 + "\n")
    
    # 1. Estadísticas Descriptivas Generales
    stats = df['Exam Score'].describe()
    print("Estadísticas Generales del Puntaje de Examen:")
    print(stats.to_frame().T.to_string(index=False))
    print("-" * 50)
    
    # 2. Rendimiento por Trabajo de Medio Tiempo (Promedio)
    job_performance = df.groupby('Part-Time Job')['Exam Score'].agg(['mean', 'count', 'min', 'max']).rename(columns={'mean': 'Promedio', 'count': 'Total Estudiantes', 'min': 'Mínimo', 'max': 'Máximo'})
    print("\nRendimiento por Trabajo de Medio Tiempo:")
    print(job_performance.to_string())
    print("-" * 50)
    
    # 3. Rendimiento por Edad (Promedio)
    age_performance = df.groupby('Age')['Exam Score'].mean().sort_index()
    print("\nPromedio de Puntaje por Edad:")
    print(age_performance.to_frame(name='Promedio Puntaje').to_string())
    print("-" * 50)
    
    # 4. Correlaciones rápidas
    correlations = df[['Study Hours', 'Sleep Hours', 'Total Screen Time', 'Exam Score']].corr()['Exam Score'].drop('Exam Score')
    print("\nCorrelación con el Puntaje de Examen:")
    print(correlations.to_frame(name='Correlación').to_string())
    print("="*50)

if __name__ == "__main__":
    generate_report()
