import pandas as pd
import os

def generate_report():
    # Caminos de archivos
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(current_dir, "..", "datos", "student_performance_dataset_cleaned.csv")
    output_path = os.path.join(current_dir, "..", "ANALISIS_RENDIMIENTO.md")
    
    if not os.path.exists(data_path):
        print(f"Error: No se encontró el archivo en {data_path}")
        return

    print(f"Cargando datos desde: {data_path}...")
    # Cargar datos
    df = pd.read_csv(data_path)
    print(f"Datos cargados: {len(df)} registros encontrados.")
    
    # 1. Estadísticas Descriptivas Generales
    stats = df['Exam Score'].describe().to_frame().T
    
    # 2. Rendimiento por Trabajo de Medio Tiempo (Promedio)
    job_performance = df.groupby('Part-Time Job')['Exam Score'].agg(['mean', 'count', 'min', 'max']).rename(columns={'mean': 'Promedio', 'count': 'Total Estudiantes', 'min': 'Mínimo', 'max': 'Máximo'})
    
    # 3. Rendimiento por Edad (Promedio)
    age_performance = df.groupby('Age')['Exam Score'].mean().sort_index().to_frame(name='Promedio Puntaje')
    
    # 4. Correlaciones rápidas
    correlations = df[['Study Hours', 'Sleep Hours', 'Total Screen Time', 'Exam Score']].corr()['Exam Score'].drop('Exam Score').to_frame(name='Correlación')

    # Generar contenido Markdown
    md_content = f"""# Análisis de Rendimiento Académico

## 1. Estadísticas Generales del Puntaje de Examen
{stats.to_markdown(index=False)}

## 2. Rendimiento por Trabajo de Medio Tiempo
{job_performance.to_markdown()}

## 3. Promedio de Puntaje por Edad
{age_performance.to_markdown()}

## 4. Correlación con el Puntaje de Examen
{correlations.to_markdown()}

---
*Reporte generado automáticamente por academic_report.py*
"""
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    
    print(f"\nReporte Markdown generado exitosamente en: {output_path}")
    print("\n" + "="*50)
    print("RESUMEN MOSTRADO EN CONSOLA")
    print("="*50)
    print(md_content)

if __name__ == "__main__":
    generate_report()
