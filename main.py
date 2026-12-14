import customtkinter as ctk
from pathlib import Path

from database import initialize_database
from ui import ExpenseTrackerApp


# ==============================
# APPLICATION SETTINGS
# ==============================

APP_NAME = "Expense Tracker"

WINDOW_WIDTH = 1100
WINDOW_HEIGHT = 700

APPEARANCE_MODE = "dark"
COLOR_THEME = "blue"

ICON_PATH = Path(__file__).parent / "assets" / "expense_tracker_icon.ico"


# ==============================
# INITIALIZE APPLICATION
# ==============================

def main():

    ctk.set_appearance_mode(APPEARANCE_MODE)
    ctk.set_default_color_theme(COLOR_THEME)

    initialize_database()

    app = ExpenseTrackerApp()

    app.title(APP_NAME)

    app.geometry(
        f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}"
    )

    app.minsize(900, 600)

    # Application Icon
    if ICON_PATH.exists():
        app.iconbitmap(str(ICON_PATH))

    app.mainloop()


# ==============================
# APPLICATION ENTRY POINT
# ==============================

if __name__ == "__main__":
    main()