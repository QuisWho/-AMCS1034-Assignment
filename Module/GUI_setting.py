
import tkinter as tk
from tkinter import ttk, messagebox

try:
    from .theme import apply_theme
    from .Setting_management import load_settings, save_settings
except ImportError:
    from theme import apply_theme
    from Setting_management import load_settings, save_settings


class SettingsPage(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent, padding=50)
        apply_theme(self)
