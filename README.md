# VaultX - Password Manager (Python + Tkinter)

## Step 1: Master Password Login Screen
This step creates the project skeleton and implements the **Master Password Login Screen** using **Tkinter**.

### What’s included
- `main.py` - Entry point. Initializes the DB schema and opens the login window.
- `ui_login.py` - Master Password UI + validation + first-launch set + subsequent-launch verify.
- `database.py` - SQLite schema + secure PBKDF2-HMAC-SHA256 hashing for the master password.
- `passwords.db` - SQLite database file (created on first run).

## Step 2: Dashboard Shell (Authenticated UI)
After successful master-password login/setup, VaultX opens a dashboard window with a modern navigation shell.

### What’s included
- `ui_dashboard.py` - Authenticated dashboard UI with navigation placeholders (Passwords / Password Generator / Settings).

> Full CRUD, password generator, strength meter, export, and dark theme will be implemented in later steps.

## How to run (VS Code)
1. Open the folder `VaultX` in VS Code.
2. Ensure you have Python installed.
3. (Recommended) Create/activate a virtual environment:
   - Windows (PowerShell):
     ```powershell
     py -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
4. Run:
   ```powershell
   python main.py
   ```

## Libraries needed
Step 1 & 2 use only Python standard libraries:
- `tkinter`
- `sqlite3`

No additional installations are required.

