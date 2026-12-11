from tkinter import ttk

def aplicar_estilos(ventana):
    estilo = ttk.Style(ventana)
    estilo.theme_use("clam")

    estilo.configure("TFrame", background="#1b2f62")
    estilo.configure(
        "TLabel",
        background="#1B2f62",
        foreground="#FFFFFF",
        borderwidth=1,
        font=("Segoe UI", 10, "bold"),
    )
    estilo.configure("TLabelframe", background="#1b2f62")
    estilo.configure(
        "TLabelframe.Label",
        background="#1b2f62",
        foreground="#FFFFFF",
        font=("Segoe UI", 10, "bold"),
    )
    estilo.configure("TButton", font=("Segoe UI", 10), padding=8)
    estilo.configure(
        "Accent.TButton",
        background="#656565",
        foreground="white",
        font=("Segoe UI", 10, "bold"),
    )
    estilo.configure("TEntry", padding=6)