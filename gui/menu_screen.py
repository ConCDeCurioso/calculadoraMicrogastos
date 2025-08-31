import tkinter as tk
from tkinter import ttk
from tkinter.font import Font
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from resources.language import MESSAGES

class MenuScreen(ttk.Frame):
    def __init__(self, controller, lang_code, has_data: bool):
        super().__init__(controller.root)
        self.controller = controller
        self.lang_code = lang_code
        self.lang = MESSAGES.get(self.lang_code, MESSAGES["es"])

        # Fonts dinámicos
        self.btn_font = Font(family="Segoe UI", size=14)
        self.title_font = Font(family="Segoe UI", size=20, weight="bold")

        # Logo
        logo = tk.PhotoImage(file="img/imb-pc.png")
        self.logo_label = ttk.Label(self, image=logo)
        self.logo_label.image = logo
        self.logo_label.pack(pady=10)

        # Título
        self.title_label = ttk.Label(self, text=self.lang["menu_title"], font=self.title_font)
        self.title_label.pack(pady=5)

        # Contenedor botones
        content = ttk.Frame(self)
        content.pack(expand=True)

        # Inicializar estilos
        self._init_styles()

        # Botones con diferentes estilos
        self.btn_expenses = ttk.Button(
            content, text=self.lang["menu_enter_expenses"], style="PrimaryMenu.TButton"
        )
        self.btn_reports = ttk.Button(
            content, text=self.lang["menu_view_reports"], style="InfoMenu.TButton"
        )
        self.btn_savings = ttk.Button(
            content, text=self.lang["menu_view_savings"], style="SuccessMenu.TButton"
        )
        self.btn_exit = ttk.Button(
            content, text=self.lang["menu_exit"], style="DangerMenu.TButton",
            command=self.controller.root.quit
        )

        # Empaquetar botones
        for b in (self.btn_expenses, self.btn_reports, self.btn_savings, self.btn_exit):
            b.pack(fill="x", padx=200, pady=8, ipady=12)

        # Botón cambiar idioma
        self.lang_button = ttk.Button(
            self, text=self.lang["menu_change_language"], style="Info.TButton",
            command=lambda: self.controller.show_language_screen()
        )
        self.lang_button.place(x=10, y=10)

        # Botón tema oscuro/claro
        self.theme_icon_light = tk.PhotoImage(file="img/moon.png")
        self.theme_icon_dark = tk.PhotoImage(file="img/sun.png")
        self.theme_button = ttk.Label(self, image=self.theme_icon_light, cursor="hand2")
        self.theme_button.image = self.theme_icon_light
        self.theme_button.bind("<Button-1>", lambda e: self.controller.toggle_theme())
        self.theme_button.place(relx=1.0, x=-40, y=10, anchor="ne")

        # Bind resize
        controller.root.bind("<Configure>", self._resize_fonts)

    def _init_styles(self):
        """Inicializa estilos de botones con colores únicos"""
        style = ttk.Style()

        style.configure("PrimaryMenu.TButton", font=self.btn_font, bootstyle=PRIMARY)
        style.configure("InfoMenu.TButton", font=self.btn_font, bootstyle=INFO)
        style.configure("SuccessMenu.TButton", font=self.btn_font, bootstyle=SUCCESS)
        style.configure("DangerMenu.TButton", font=self.btn_font, bootstyle=DANGER)

    def _resize_fonts(self, event=None):
        """Escala fuentes y paddings dinámicamente"""
        h = self.controller.root.winfo_height()
        w = self.controller.root.winfo_width()

        btn_size = max(12, min(int(h / 30), 24))
        title_size = max(18, min(int(h / 22), 32))

        self.btn_font.configure(size=btn_size)
        self.title_font.configure(size=title_size)

        # Reaplicar estilos con nueva fuente
        self._init_styles()

        # Ajustar padding de botones
        padx = max(120, int(w * 0.15))
        ipady = max(10, int(h / 60))
        for b in (self.btn_expenses, self.btn_reports, self.btn_savings, self.btn_exit):
            b.pack_configure(padx=padx, pady=10, ipady=ipady)

        self.title_label.config(font=self.title_font)

    def update_theme_icon(self, dark: bool):
        """Cambia icono según tema"""
        if dark:
            self.theme_button.config(image=self.theme_icon_dark)
            self.theme_button.image = self.theme_icon_dark
        else:
            self.theme_button.config(image=self.theme_icon_light)
            self.theme_button.image = self.theme_icon_light
