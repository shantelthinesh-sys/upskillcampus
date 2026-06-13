"""VaultX - Dashboard UI

Step 2:
- Provides a modern dashboard shell after master-password authentication.
- Includes navigation buttons (Password Manager, Generator, Settings).

Note:
Actual password CRUD and generator logic will be implemented in later steps.
This file only provides the navigation/dashboard foundation so the app feels complete.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class DashboardWindow:
    """Main authenticated dashboard window."""

    def __init__(self, master: tk.Tk, username: str | None = None) -> None:
        self.master = master
        self.username = username or "User"

        # We use a Toplevel so the login window can be destroyed independently.
        self.window = tk.Toplevel(master)
        self.window.title("VaultX - Secure Password Manager")
        self.window.geometry("980x620")
        self.window.minsize(860, 520)

        # Configure resizing
        self.window.columnconfigure(0, weight=0)
        self.window.columnconfigure(1, weight=1)
        self.window.rowconfigure(0, weight=1)

        # Build UI
        self._build_layout()

    def _build_layout(self) -> None:
        """Create dashboard layout and widgets."""

        # Left sidebar
        sidebar = ttk.Frame(self.window, padding=(14, 14))
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.columnconfigure(0, weight=1)

        app_title = ttk.Label(
            sidebar,
            text="VaultX",
            font=("Segoe UI", 18, "bold"),
        )
        app_title.grid(row=0, column=0, sticky="w", pady=(4, 20))

        self.status_label = ttk.Label(
            sidebar,
            text="Authenticated",
            font=("Segoe UI", 10, "bold"),
        )
        self.status_label.grid(row=1, column=0, sticky="w", pady=(0, 18))

        nav_frame = ttk.LabelFrame(sidebar, text="Navigation", padding=12)
        nav_frame.grid(row=2, column=0, sticky="ew", pady=(0, 12))

        self.btn_passwords = ttk.Button(
            nav_frame,
            text="Passwords",
            command=self._show_placeholder,
        )
        self.btn_passwords.grid(row=0, column=0, sticky="ew", pady=6)

        self.btn_generator = ttk.Button(
            nav_frame,
            text="Password Generator",
            command=self._show_placeholder,
        )
        self.btn_generator.grid(row=1, column=0, sticky="ew", pady=6)

        self.btn_settings = ttk.Button(
            nav_frame,
            text="Settings",
            command=self._show_placeholder,
        )
        self.btn_settings.grid(row=2, column=0, sticky="ew", pady=6)

        # Main content area
        content = ttk.Frame(self.window, padding=(18, 18))
        content.grid(row=0, column=1, sticky="nsew")
        content.columnconfigure(0, weight=1)
        content.rowconfigure(0, weight=1)

        header = ttk.Frame(content)
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)

        self.h1 = ttk.Label(
            header,
            text="Secure Password Manager",
            font=("Segoe UI", 22, "bold"),
        )
        self.h1.grid(row=0, column=0, sticky="w")

        self.subheader = ttk.Label(
            header,
            text=f"Welcome, {self.username}",
            font=("Segoe UI", 11),
        )
        self.subheader.grid(row=1, column=0, sticky="w", pady=(4, 0))

        self.main_panel = ttk.Frame(content, padding=12)
        self.main_panel.grid(row=1, column=0, sticky="nsew", pady=(14, 0))
        self.main_panel.columnconfigure(0, weight=1)
        self.main_panel.rowconfigure(0, weight=1)

        self._show_placeholder()

    def _show_placeholder(self) -> None:
        """Show placeholder content for navigation targets."""
        for child in self.main_panel.winfo_children():
            child.destroy()

        placeholder = ttk.Label(
            self.main_panel,
            text="This section will be implemented in Step 3+.",
            font=("Segoe UI", 13),
        )
        placeholder.grid(row=0, column=0, sticky="w")

        info = ttk.Label(
            self.main_panel,
            text=(
                "Next steps will include:\n"
                "- Password CRUD (Add / View / Search / Update / Delete)\n"
                "- Password generator\n"
                "- Strength meter + export\n"
                "- Dark theme UI\n"
            ),
            justify="left",
            font=("Segoe UI", 10),
        )
        info.grid(row=1, column=0, sticky="w", pady=(12, 0))

