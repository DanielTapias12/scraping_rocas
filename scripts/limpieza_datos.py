import pandas as pd
import os

def limpiar_datos():
    # Rutas de archivos
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_file = os.path.join(base_path, "datos", "student_performance_dataset.csv")
    output_file = os.path.join(base_path, "datos", "student_performance_dataset_cleaned.csv")

    if not os.path.exists(input_file):
        print(f"Error: No se encontró el archivo {input_file}")
        return

    print(f"Cargando dataset desde: {input_file}")
    df = pd.read_csv(input_file)

    # 1. Información inicial
    print("\n--- Resumen inicial ---")
    print(df.info())
    print("\nValores nulos por columna:")
    print(df.isnull().sum())

    # 2. Corregir valores nulos (si los hubiera)
    # En este dataset sintético no debería haber, pero es buena práctica
    if df.isnull().values.any():
        print("\nLimpiando valores nulos...")
        df = df.dropna()

    # 3. Eliminar duplicados
    duplicados = df.duplicated().sum()
    if duplicados > 0:
        print(f"\nEliminando {duplicados} registros duplicados...")
        df = df.drop_duplicates()

    # 4. Validar rangos lógicos
    print("\nValidando rangos de datos...")
    
    # Ejemplo: Asegurar que Exam Score esté entre 0 y 100
    score_out_of_range = df[(df['Exam Score'] < 0) | (df['Exam Score'] > 100)].count().sum()
    if score_out_of_range > 0:
        print(f"Corrigiendo {score_out_of_range} puntajes fuera de rango.")
        df['Exam Score'] = df['Exam Score'].clip(0, 100)

    # 5. Guardar el dataset limpio
    df.to_csv(output_file, index=False)
    print(f"\n--- Proceso completado ---")
    print(f"Dataset limpio guardado en: {output_file}")
    print(f"Total registros finales: {len(df)}")

if __name__ == "__main__":
    limpiar_datos()
