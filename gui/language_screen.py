import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import PRIMARY, INFO
from PIL import Image, ImageTk
import tkinter.font as tkFont


class LanguageScreen(ttk.Frame):
    """
    Pantalla de selección de idioma.
    - Botones con colores únicos (Español=PRIMARY, English=INFO)
    - Texto y botones se escalan correctamente
    - Espaciado vertical/alto de botón dinámico (sin pegarse ni tapar título)
    - Ícono de tema arriba derecha
    """

    def __init__(self, controller):
        super().__init__(controller.root)
        self.controller = controller

        # Grid base centrado
        self.grid_rowconfigure((0, 1, 2, 3, 4), weight=1)
        self.grid_columnconfigure(0, weight=1)

        # ---- Fuentes dinámicas (UN SOLO LUGAR) ----
        self.title_font = tkFont.Font(family="Arial", size=20, weight="bold")
        self.btn_font = tkFont.Font(family="Arial", size=14)
        # Hacemos que TODOS los TButton creados en esta ventana usen btn_font
        self.controller.root.option_add("*TButton.Font", self.btn_font)

        # ---- Logo (más grande) ----
        try:
            logo_img = Image.open("img/imb-pc.png").resize((170, 170))
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            logo_label = ttk.Label(self, image=self.logo_photo)
        except Exception:
            logo_label = ttk.Label(self, text="IMB-PC", font=self.title_font)
        logo_label.grid(row=0, column=0, pady=10)

        # ---- Ícono de tema (arriba derecha) ----
        icon_path = "img/moon.png" if self.controller.current_theme == "cosmo" else "img/sun.png"
        self._set_theme_icon(icon_path)

        # ---- Título ----
        self.title_label = ttk.Label(
            self,
            text="Bienvenido a la Calculadora de Microgastos",
            font=self.title_font,
        )
        self.title_label.grid(row=1, column=0, pady=10)

        # ---- Botones de idioma con colores distintos ----
        self.btn_es = ttk.Button(
            self,
            text="Español",
            bootstyle=PRIMARY,
            command=lambda: self.select_language("es"),
        )
        self.btn_es.grid(row=2, column=0, sticky="nsew", padx=160, pady=12, ipady=12)

        self.btn_en = ttk.Button(
            self,
            text="English",
            bootstyle=INFO,
            command=lambda: self.select_language("en"),
        )
        self.btn_en.grid(row=3, column=0, sticky="nsew", padx=160, pady=12, ipady=12)

        # Redimensionado dinámico
        self.bind("<Configure>", self._on_resize)

    # ---------- Helpers ----------
    def _set_theme_icon(self, path: str):
        try:
            icon_img = Image.open(path).resize((30, 30))
            self.theme_photo = ImageTk.PhotoImage(icon_img)
            if hasattr(self, "theme_button"):
                self.theme_button.config(image=self.theme_photo)
            else:
                self.theme_button = tk.Label(self, image=self.theme_photo, cursor="hand2")
                self.theme_button.place(relx=0.985, y=12, anchor="ne")  # pegado pero con un pequeño margen
                self.theme_button.bind("<Button-1>", lambda e: self._toggle_theme_icon())
        except Exception:
            # Si no hay ícono, no rompemos la UI
            pass

    def _toggle_theme_icon(self):
        self.controller.toggle_theme()
        new_icon = "img/moon.png" if self.controller.current_theme == "cosmo" else "img/sun.png"
        self._set_theme_icon(new_icon)

    def _on_resize(self, event):
        # Alturas y fuente en función del alto de la ventana (suave y acotado)
        h = max(event.height, 1)
        w = max(event.width, 1)

        btn_size = max(14, min(int(h / 32), 24))     # 14..24
        title_size = max(18, min(int(h / 26), 30))   # 18..30

        self.btn_font.configure(size=btn_size)
        self.title_font.configure(size=title_size)

        # Altura y espaciado de botones para que no se peguen ni tapen el título
        ipady = max(10, min(int(h / 60), 20))        # 10..20
        pady = max(10, min(int(h / 70), 18))         # 10..18
        padx = max(140, min(int(w * 0.17), 240))     # 140..240 (evita botones excesivamente anchos)

        for b in (self.btn_es, self.btn_en):
            b.grid_configure(ipady=ipady, pady=pady, padx=padx)

    # ---------- Navegación ----------
    def select_language(self, lang_code: str):
        self.controller.show_menu_screen(lang_code)