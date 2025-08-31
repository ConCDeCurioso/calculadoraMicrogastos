import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import tkinter as tk
from gui.language_screen import LanguageScreen
from gui.menu_screen import MenuScreen


class AppController:
    def __init__(self):
        # Tema por defecto (claro) y ventana con tamaño inicial amplio + mínimo
        self.root = ttk.Window(themename="cosmo")
        self.root.title("Calculadora de Microgastos")
        self.root.geometry("1050x700")     # tamaño inicial más grande
        self.root.minsize(920, 620)        # tamaño mínimo para que no se deforme
        self.current_theme = "cosmo"
        self.style = ttk.Style()

        self.current_frame = None
        self.lang_code = "es"
        self.has_data = False  # cuando tengas datos reales, ponlo True

        self.show_language_screen()

    # ---------- Navegación de pantallas ----------
    def _swap_frame(self, new_frame: tk.Frame):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = new_frame
        self.current_frame.pack(fill="both", expand=True)

    def show_language_screen(self):
        self._swap_frame(LanguageScreen(self))

    def show_menu_screen(self, lang_code: str = None):
        if lang_code:
            self.lang_code = lang_code
        self._swap_frame(MenuScreen(self, self.lang_code, self.has_data))

    # ---------- Tema claro/oscuro ----------
    def toggle_theme(self):
        # Alterna entre cosmo (claro) y darkly (oscuro)
        self.current_theme = "darkly" if self.current_theme == "cosmo" else "cosmo"
        self.style.theme_use(self.current_theme)

    def run(self):
        self.root.mainloop()