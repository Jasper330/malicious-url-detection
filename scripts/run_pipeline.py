import os
import sys
import subprocess

def run_step(step_name, cmd):
    print(f"\n{'='*70}\n[STEP] {step_name}\nCommand: {cmd}\n{'='*70}")
    ret = subprocess.run(cmd, shell=True)
    if ret.returncode != 0:
        print(f"Error during {step_name} (Exit code: {ret.returncode})")
        sys.exit(ret.returncode)

def main():
    py_exec = sys.executable
    print("=" * 70)
    print("END-TO-END AUTOMATION PIPELINE: MALICIOUS URL DETECTION")
    print("Architecture: Character-Level CNN-BiLSTM Hybrid")
    print(f"Python interpreter: {py_exec}")
    print("=" * 70)

    # Step 1: Download & verify dataset
    run_step("1. Dataset Verification & Download", f'"{py_exec}" scripts/download_dataset.py')

    # Step 2: Train models & save checkpoints
    run_step("2. Data Preprocessing & Model Training", f'"{py_exec}" -u training/train.py')

    # Step 3: Evaluate on holdout test set
    run_step("3. Test Set Evaluation & Metric Generation", f'"{py_exec}" evaluation/evaluate.py')

    # Step 4: Generate 6 UML & architecture diagrams
    run_step("4. Architecture & UML Diagrams Generation", f'"{py_exec}" diagrams/generate_diagrams.py')

    # Step 5: Run unit tests
    run_step("5. Automated Verification & Unit Tests", f'"{py_exec}" -m unittest tests/test_pipeline.py')

    print("\n" + "=" * 70)
    print("ALL PIPELINE STEPS COMPLETED SUCCESSFULLY!")
    print("Starting Web Application at http://localhost:8000 ...")
    print("=" * 70)

    # Step 6: Start Application
    subprocess.run(f'"{py_exec}" scripts/start_app.py', shell=True)

if __name__ == "__main__":
    main()

