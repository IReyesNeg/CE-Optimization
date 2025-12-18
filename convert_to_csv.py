import os
import subprocess

def run_cdimports(folder_path):
    """
    Runs CDImports.exe inside the extracted IMDB folder.
    The executable itself generates the CSV files.
    """

    exe_path = os.path.join(folder_path, "CDImports.exe")

    if not os.path.exists(exe_path):
        raise FileNotFoundError(f"CDImports.exe not found in {folder_path}")

    print(f"Running CDImports.exe in: {folder_path}")

    # Run the executable in its own folder
    result = subprocess.run(
        [exe_path],
        cwd=folder_path,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("STDOUT:", result.stdout)
        print("STDERR:", result.stderr)
        raise RuntimeError("CDImports.exe failed")

    print("CDImports.exe completed successfully")

def run_cdexports(folder_path):
    """
    Runs CDExports.exe inside the extracted EXDB folder.
    """

    exe_path = os.path.join(folder_path, "CDExports.exe")

    if not os.path.exists(exe_path):
        raise FileNotFoundError(f"CDExports.exe not found in {folder_path}")

    print(f"Running CDExports.exe in: {folder_path}")

    result = subprocess.run(
        [exe_path],
        cwd=folder_path,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("STDOUT:", result.stdout)
        print("STDERR:", result.stderr)
        raise RuntimeError("CDExports.exe failed")

    print("CDExports.exe completed successfully")