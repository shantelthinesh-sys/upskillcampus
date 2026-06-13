"""VaultX - Password Manager (Step 1: Master Password Login Screen)

This file starts the application and launches the Tkinter login window.

Project structure (created as part of Step 1 requirements):
- main.py: Entry point for the GUI.
- database.py: Placeholder for later SQLite integration (not used in Step 1).
- passwords.db: SQLite database file (created later when database.py is implemented).
- README.md: Run instructions.
"""

import tkinter as tk
from tkinter import messagebox

from database import Database
from ui_login import LoginWindow


def main() -> None:
    """Application entry point."""

    # Initialize Tk root window
    root = tk.Tk()
    root.title("VaultX - Login")
    root.resizable(False, False)

    # Initialize database abstraction and ensure schema exists for Step 1
    db = Database(db_path="passwords.db")
    db.ensure_master_table()

    # Start login UI
    app = LoginWindow(root=root, db=db)
    app.show()


    # Run the Tkinter event loop
    root.mainloop()


if __name__ == "__main__":
    main()

