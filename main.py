from download_zip import download_latest_files
from gui_automation import run_cdimport #run_cdexport

def main():
    print("Program started")

    # Step 1: Download latest files
    downloaded_file = download_latest_files()

    if not downloaded_file:
        print("No new Census ZIP file available.")
        return

    print(f"Download completed: {downloaded_file}")

    # Step 2: Run GUI automation for CDExport and CDImport
    # These functions will save the CSV files in your BASE_FOLDER

    # try:
    #     run_cdexport("exp_censo.csv")
    # except Exception as e:
    #     print(f"Error running CDExport automation: {e}")

    try:
        run_cdimport(filename="IMP_COMM.TXT")
    except Exception as e:
        print(f"Error running CDImport automation: {e}")

    print("CSV generation completed.")

if __name__ == "__main__":
    main()

