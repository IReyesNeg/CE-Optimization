from pywinauto import Application, Desktop
from pywinauto.keyboard import send_keys
import time

CDIMPORT_EXE = r"C:\Users\ian.reyes\OneDrive - Instituto de Estadisticas de Puerto Rico\Documents\VISUALCODEPROJECTS\CE ZIP Files\IMDB2509\CDImports.exe"

def run_cdimport(filename="IMP_COMM.TXT"):
    print("CDImport.exe started...")
    app = Application(backend="uia").start(CDIMPORT_EXE)
    time.sleep(1)  # allow dialog to appear

    # Step 1: Handle "Imports Data Location?" dialog
    try:
        location_dlg = Desktop(backend="uia").window(title_re="Imports Data Location.*")
        location_dlg.wait("visible enabled ready", timeout=15)
        location_dlg.set_focus()
        print("Imports Data Location dialog detected.")

        # Click Location? button
        location_btn = location_dlg.child_window(title_re="Location\\?", control_type="Button")
        location_btn.click_input()
        print("'Location?' button clicked.")
        time.sleep(1)  # small pause for edit to be ready

    except Exception as e:
        print(f"No Imports Data Location dialog detected or error: {e}")
        return

    # Step 2: Fill out file name in the edit field
    try:
        # Focus is already on the file name edit
        # Clear existing text and type desired filename
        send_keys("^a{BACKSPACE}")   # Ctrl+A, Delete
        time.sleep(0.2)
        send_keys(filename)
        print(f"{filename} typed in the File name edit.")

        # Press Enter to confirm (works as Open button)
        send_keys("{ENTER}")
        print("Open confirmed via Enter key.")
        time.sleep(2)

    except Exception as e:
        print(f"Error filling file name: {e}")
        return

    # Step 3: Wait for main CDImport window
    try:
        main_win = Desktop(backend="uia").window(title_re="U\\.S\\. Imports of Merchandise.*")
        main_win.wait("visible enabled ready", timeout=30)
        main_win.set_focus()
        print("CDImport main window detected.")
    except Exception as e:
        print(f"Error detecting CDImport main window: {e}")
        return

    # Step 4: Select "CommodityDetail" menu item
    try:
        menu_bar = main_win.child_window(control_type="MenuBar")
        commodity_detail = menu_bar.child_window(title="CommodityDetail", control_type="MenuItem")
        commodity_detail.click_input()
        print("CommodityDetail menu item selected.")

    except Exception as e:
        print(f"Error selecting CommodityDetail: {e}")
        return

    print("CDImport initial automation completed successfully.")
