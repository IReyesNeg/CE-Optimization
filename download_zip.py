import requests
import os
import zipfile
from datetime import datetime

# -----------------------------
# Configuration
# -----------------------------
DOWNLOAD_FOLDER = r"C:\Users\ian.reyes\OneDrive - Instituto de Estadisticas de Puerto Rico\Documents\VISUALCODEPROJECTS\CE ZIP Files"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

DATASETS = [
    {
        "name": "imports",
        "base_url": "https://www.census.gov/trade/downloads/{year}/Merch/im_m/IMDB{year_short}{month}.ZIP",
        "prefix": "IMDB"
    },
    {
        "name": "exports",
        "base_url": "https://www.census.gov/trade/downloads/{year}/Merch/ex_m/EXDB{year_short}{month}.ZIP",
        "prefix": "EXDB"
    },
    {
        "name": "positions_hs10",
        "base_url": "https://www.census.gov/trade/downloads/{year}/Pos/hs10_m/POSHS10M{year_short}{month}.ZIP",
        "prefix": "POSHS10M"
    }
]

# -----------------------------
# Date logic
# -----------------------------
today = datetime.today()
year = today.year
year_short = str(year)[2:]

months_to_try = [
    today.month,
    today.month - 1,
    today.month - 2,
    today.month - 3
]

# -----------------------------
# Helper functions
# -----------------------------
def extracted_folder_exists(prefix, year_short, month_str):
    zip_name = f"{prefix}{year_short}{month_str}"
    extract_path = os.path.join(DOWNLOAD_FOLDER, zip_name)
    return os.path.isdir(extract_path)

def extract_zip(zip_path):
    zip_name = os.path.splitext(os.path.basename(zip_path))[0]
    extract_path = os.path.join(DOWNLOAD_FOLDER, zip_name)

    if os.path.exists(extract_path):
        print(f"Already extracted: {extract_path}")
        return extract_path

    print(f"Extracting {zip_path} → {extract_path}")
    os.makedirs(extract_path, exist_ok=True)

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_path)

    print(f"Extraction completed: {extract_path}")
    return extract_path


def delete_zip(zip_path):
    if os.path.exists(zip_path):
        os.remove(zip_path)
        print(f"Deleted ZIP: {zip_path}")


def download_and_process(url, filename, prefix, year_short, month_str):
    zip_path = os.path.join(DOWNLOAD_FOLDER, filename)

    # 1️⃣ Check if already extracted
    if extracted_folder_exists(prefix, year_short, month_str):
        print(f"Already extracted, skipping download: {prefix}{year_short}{month_str}")
        return True

    # 2️⃣ ZIP exists but not extracted
    if os.path.exists(zip_path):
        print(f"ZIP already exists: {filename}")
        extract_zip(zip_path)
        delete_zip(zip_path)
        return True

    # 3️⃣ Check availability before downloading
    response = requests.head(url)
    if response.status_code != 200:
        print(f"Not available: {url}")
        return False

    # 4️⃣ Download
    print(f"Downloading {filename}")
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(zip_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)

    extract_zip(zip_path)
    delete_zip(zip_path)
    return True



# -----------------------------
# Main monthly function
# -----------------------------
def download_latest_files():
    for month in months_to_try:
        if month < 1:
            continue

        month_str = f"{month:02d}"
        print(f"\nChecking month: {year}-{month_str}")

        all_found = True

        for dataset in DATASETS:
            filename = f"{dataset['prefix']}{year_short}{month_str}.ZIP"
            url = dataset["base_url"].format(
                year=year,
                year_short=year_short,
                month=month_str
            )

            found = download_and_process(
                url, 
                filename, 
                dataset["prefix"], 
                year_short, 
                month_str)
            if not found:
                all_found = False

        # Only accept month if ALL datasets exist
        if all_found:
            print(f"\n✔ All datasets processed for {year}-{month_str}")
            return month_str

        print(f"✖ Incomplete data for {year}-{month_str}, trying previous month...")

    print("No complete monthly dataset found.")
    return None