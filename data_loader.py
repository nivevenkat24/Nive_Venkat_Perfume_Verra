import kagglehub
import pandas as pd
import os

def load_data():
    print("Downloading dataset...")
    # Download latest version
    path = kagglehub.dataset_download("kanchana1990/perfume-e-commerce-dataset-2024")
    
    print("Path to dataset files:", path)
    
    # List files in the directory
    files = os.listdir(path)
    print("Files found:", files)
    
    dfs = {}
    for file in files:
        if file.endswith('.csv'):
            file_path = os.path.join(path, file)
            print(f"Loading {file}...")
            try:
                df = pd.read_csv(file_path)
                dfs[file] = df
                print(f"Loaded {file} with shape {df.shape}")
                print(df.head())
            except Exception as e:
                print(f"Error loading {file}: {e}")
                
    return dfs

if __name__ == "__main__":
    load_data()
