"""VaultX - Master Password Login Screen (Tkinter)

This module contains the login window UI.

Step 1 implemented:
- Master Password + Confirm input.
- Input validation.
- First-launch flow: if no master password exists, store it.
- Subsequent-launch flow: verify entered master password.
- Error handling.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from database import Database

from ui_dashboard import DashboardWindow


class LoginWindow:
    """Encapsulates the login screen UI."""


    def __init__(self, root: tk.Tk, db: Database) -> None:
        self.root = root
        self.db = db

        # Tkinter StringVars to hold user input
        self.var_password = tk.StringVar()
        self.var_confirm = tk.StringVar()

        # Build UI elements
        self._build_ui()

    def _build_ui(self) -> None:
        """Create and place widgets for the login screen."""

        # Outer frame for padding
        container = ttk.Frame(self.root, padding=18)
        container.grid(row=0, column=0, sticky="nsew")

        # Title
        title = ttk.Label(container, text="VaultX", font=("Segoe UI", 18, "bold"))
        title.grid(row=0, column=0, columnspan=2, pady=(0, 10))

        self.subtitle = ttk.Label(
            container,
            text="Enter your Master Password",
            font=("Segoe UI", 11),
        )
        self.subtitle.grid(row=1, column=0, columnspan=2, pady=(0, 18))

        # Master password field
        ttk.Label(container, text="Master Password:").grid(
            row=2, column=0, sticky="w", pady=(0, 6)
        )
        self.entry_password = ttk.Entry(
            container,
            textvariable=self.var_password,
            show="*",
            width=28,
        )
        self.entry_password.grid(row=2, column=1, sticky="e", pady=(0, 6))

        # Confirm password field
        ttk.Label(container, text="Confirm Password:").grid(
            row=3, column=0, sticky="w", pady=(0, 6)
        )
        self.entry_confirm = ttk.Entry(
            container,
            textvariable=self.var_confirm,
            show="*",
            width=28,
        )
        self.entry_confirm.grid(row=3, column=1, sticky="e", pady=(0, 6))

        # Error message label (updated by validation)
        self.lbl_error = ttk.Label(container, text="", foreground="#b00020")
        self.lbl_error.grid(row=4, column=0, columnspan=2, pady=(4, 8))

        # Button row
        btn_frame = ttk.Frame(container)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=(10, 0), sticky="ew")

        self.btn_login = ttk.Button(btn_frame, text="Login", command=self.on_login)
        self.btn_login.grid(row=0, column=0, padx=(0, 8), sticky="w")

        self.btn_clear = ttk.Button(btn_frame, text="Clear", command=self.on_clear)
        self.btn_clear.grid(row=0, column=1, sticky="e")

        # Make the window respond nicely to resizing (even though it's fixed size)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        # Decide whether this is first-launch
        self._sync_mode_ui()

        # Focus first input
        self.entry_password.focus_set()

    def _sync_mode_ui(self) -> None:
        """Update subtitle/button labels based on first-launch state."""
        try:
            if self.db.is_master_set():
                self.subtitle.config(text="Enter your Master Password")
                self.btn_login.config(text="Login")
            else:
                self.subtitle.config(text="Set your Master Password")
                self.btn_login.config(text="Create & Login")
        except Exception:
            # If DB check fails for any reason, keep default UI.
            pass

    def show(self) -> None:
        """Display the login window."""
        return

    def _validate(self) -> tuple[bool, str]:
        """Validate the user's input.

        Returns:
            (is_valid, error_message)
        """

        pw = self.var_password.get().strip()
        cpw = self.var_confirm.get().strip()

        if not pw:
            return False, "Master Password cannot be empty."
        if not cpw:
            return False, "Confirm Password cannot be empty."
        if pw != cpw:
            return False, "Passwords do not match."
        if len(pw) < 8:
            return False, "Master Password must be at least 8 characters."

        return True, ""

    def on_login(self) -> None:
        """Handle Login button click.

        Step 1 behavior:
        - If master password is not set: create it.
        - Otherwise: verify it.
        """

        try:
            is_valid, err = self._validate()
            self.lbl_error.config(text="" if is_valid else err)

            if not is_valid:
                return

            password = self.var_password.get().strip()

            if not self.db.is_master_set():
                # First launch: store master password
                self.db.set_master_password(password)
                messagebox.showinfo(
                    "Master Password Created",
                    "Master password has been set successfully.",
                )
                self._sync_mode_ui()

                # Open dashboard after creation
                self._open_dashboard()
                return

            # Subsequent launches: verify
            if self.db.verify_master_password(password):
                messagebox.showinfo(
                    "Login Successful",
                    "Master password verified successfully.",
                )
                self._open_dashboard()
            else:
                self.lbl_error.config(text="Incorrect Master Password.")


        except RuntimeError as exc:
            # E.g., when set_master_password is called but master already exists
            messagebox.showerror("Error", str(exc))
        except Exception as exc:
            messagebox.showerror("Error", f"An unexpected error occurred: {exc}")

    def _open_dashboard(self) -> None:
        """Open the authenticated dashboard window."""
        # Create the dashboard window (Toplevel)
        DashboardWindow(master=self.root, username="User")

        # Close/hide login window
        try:
            self.root.destroy()
        except Exception:
            pass

    def on_clear(self) -> None:
        """Clear input fields and error messages."""
        self.var_password.set("")
        self.var_confirm.set("")
        self.lbl_error.config(text="")
        self.entry_password.focus_set()


