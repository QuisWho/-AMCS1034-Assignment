# Shared visual theme for Laundry Service Assistant
import tkinter as tk
from tkinter import ttk


COLORS = {
    "navy": "#172D4D",
    "blue": "#2563EB",
    "blue_active": "#1D4ED8",
    "background": "#F1F5F9",
    "white": "#FFFFFF",
    "text": "#334155",
    "muted": "#64748B",
    "border": "#CBD5E1",
    "selected": "#DBEAFE",
}


FONTS = {
    "default": ("Segoe UI", 10),
    "button": ("Segoe UI", 10, "bold"),
    "heading": ("Segoe UI", 18, "bold"),
}


def apply_theme(root):
    """Apply the shared ttk theme to a Tkinter root window."""
    # Tk root windows accept bg; ttk.Frame pages use the TFrame style instead.
    try:
        root.configure(bg=COLORS["background"])
    except tk.TclError:
        pass

    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure(
        "TFrame",
        background=COLORS["background"]
    )

    
    style.configure(
        "Card.TFrame",
        background=COLORS["white"],
        relief='solid',#边框样式
        borderwidth=1,#边框宽度
        padding=15#内部留白
    )

    style.configure(
    "Card.TLabel",
    background=COLORS["white"],
    foreground=COLORS["text"],
    font=FONTS["default"]
    )

    style.configure(
        "TLabel",
        background=COLORS["background"],
        foreground=COLORS["text"],
        font=FONTS["default"]
    )

    style.configure(
        "TButton",
        font=FONTS["default"],
        padding=(12, 7),
        background=COLORS["white"],
        foreground=COLORS["text"],
        bordercolor=COLORS["border"]
    )
    style.map(
        "TButton",
        background=[("active", "#E2E8F0")],
        foreground=[("disabled", COLORS["muted"])]
    )

    style.configure(
        "Primary.TButton",
        font=FONTS["button"],
        padding=(14, 8),
        background=COLORS["blue"],
        foreground=COLORS["white"],
        bordercolor=COLORS["blue"]
    )
    style.map(
        "Primary.TButton",
        background=[
            ("pressed", COLORS["blue_active"]),
            ("active", COLORS["blue_active"])
        ],
        foreground=[("disabled", "#CBD5E1")]
    )

    style.configure(
        "TEntry",
        font=FONTS["default"],
        padding=7,
        fieldbackground=COLORS["white"]
    )

    style.configure(
        "TCombobox",
        font=FONTS["default"],
        padding=5,
        fieldbackground=COLORS["white"]
    )

    style.configure(
        "TCheckbutton",
        background=COLORS["background"],
        foreground=COLORS["text"],
        font=FONTS["default"]
    )
    style.map(
        "TCheckbutton",
        background=[("active", COLORS["background"])]
    )

    style.configure(
        "Treeview",
        font=FONTS["default"],
        rowheight=26,
        background=COLORS["white"],
        fieldbackground=COLORS["white"],
        foreground=COLORS["text"]
    )
    style.configure(
        "Treeview.Heading",
        font=FONTS["button"],
        padding=8,
        background="#E2E8F0",
        foreground=COLORS["navy"]
    )
    style.map(
        "Treeview",
        background=[("selected", COLORS["selected"])],
        foreground=[("selected", COLORS["navy"])]
    )
    style.configure(
    "Quick.TButton",
    font=("Segoe UI", 11, "bold"),
    padding=(15, 12),
    background=COLORS["white"],
    foreground=COLORS["blue"],
    bordercolor=COLORS["border"]
    )
