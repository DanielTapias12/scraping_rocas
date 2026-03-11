import pandas as pd
import json
import os

def export_data():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(current_dir, "..", "datos", "student_performance_dataset_cleaned.csv")
    output_path = os.path.join(current_dir, "..", "datos", "data.json")
    
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found")
        return
        
    df = pd.read_csv(input_path)
    # Convert dataframe to a list of records (dicts)
    data = df.to_dict(orient='records')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
        
    print(f"Exported {len(data)} records to {output_path}")

if __name__ == "__main__":
    export_data()
