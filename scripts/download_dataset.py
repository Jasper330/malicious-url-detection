import os
import shutil
import kagglehub
import pandas as pd

def main():
    print("Initiating dataset download via kagglehub...")
    raw_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "raw")
    os.makedirs(raw_dir, exist_ok=True)
    
    target_csv = os.path.join(raw_dir, "malicious_phish.csv")
    if os.path.exists(target_csv):
        print(f"Dataset already exists at {target_csv}")
        return

    try:
        path = kagglehub.dataset_download("sid321axn/malicious-urls-dataset")
        print(f"Downloaded to cache: {path}")
        
        # Check files in downloaded path
        for fname in os.listdir(path):
            src_file = os.path.join(path, fname)
            dst_file = os.path.join(raw_dir, fname)
            if fname.endswith(".csv"):
                print(f"Copying {fname} to {dst_file}...")
                shutil.copyfile(src_file, dst_file)
                
        print("Dataset copy complete.")
    except Exception as e:
        print(f"Kagglehub download encountered an error: {e}")

if __name__ == "__main__":
    main()

