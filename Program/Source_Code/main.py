from pathlib import Path

from helpers.validator import LaundryError
from services.laundry_service import LaundryService
from services.penyimpanan import PenyimpananJSON
from ui.menu import Menu


def main():
    path = Path(__file__).parent / "data" / "data.json"
    try:
        Menu(LaundryService(PenyimpananJSON(path))).jalankan()
    except LaundryError as e:
        print("Error:", e)
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")


if __name__ == "__main__":
    main()
