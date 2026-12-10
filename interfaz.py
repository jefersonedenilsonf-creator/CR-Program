import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os

from comparar_carpetas import comparar_carpetas
from Style import aplicar_estilos
from PIL import Image, ImageTk

ventana = tk.Tk()
ventana.title("Comparador de archivos en carpetas")
ventana.geometry("700x500")
aplicar_estilos(ventana)

ruta_imagen = os.path.join(
    os.path.dirname(__file__),
    "imagenes",
    "logo.png"
)

marco_superior = ttk.Frame(ventana)
marco_superior.pack(fill="x")

marco_controles = ttk.Frame(marco_superior, padding=10)
marco_controles.pack(side="left", fill="x", expand=True)

marco_logo = tk.Frame(marco_superior, background="#1b2f62", width=300)
marco_logo.pack(side="right", fill="y")

if os.path.exists(ruta_imagen):
    logo = Image.open(ruta_imagen)
    logo.thumbnail((300, 200))
    imagen = ImageTk.PhotoImage(logo)
    etiqueta_imagen = tk.Label(
        marco_logo,
        image=imagen,
        background="#1b2f62"
    )
    etiqueta_imagen.image = imagen
    etiqueta_imagen.pack(anchor="ne", padx=10, pady=10)

carpeta1 = tk.StringVar()
carpeta2 = tk.StringVar()


def examinar_carpeta(variable):
    ruta = filedialog.askdirectory()
    if ruta:
        variable.set(ruta)


def comparar():
    ruta1 = carpeta1.get().strip()
    ruta2 = carpeta2.get().strip()

    if not ruta1 or not ruta2:
        messagebox.showwarning(
            "Error",
            "Por favor, selecciona dos carpetas."
        )
        return

    try:
        texto = comparar_carpetas(ruta1, ruta2)
    except (OSError, NotADirectoryError) as error:
        messagebox.showerror("Error", str(error))
        return

    resultado.delete("1.0", tk.END)
    resultado.insert("1.0", texto)


ttk.Label(marco_controles, text="Carpeta 1").grid(
    row=0, column=0, sticky="w", pady=5
)
entrada1 = ttk.Entry(marco_controles, textvariable=carpeta1, width=42)
entrada1.grid(row=1, column=0, padx=5)
ttk.Button(
    marco_controles,
    text="Examinar",
    command=lambda: examinar_carpeta(carpeta1)
).grid(row=1, column=1)

ttk.Label(marco_controles, text="Carpeta 2").grid(
    row=2, column=0, sticky="w", pady=5
)
entrada2 = ttk.Entry(marco_controles, textvariable=carpeta2, width=42)
entrada2.grid(row=3, column=0, padx=5)
ttk.Button(
    marco_controles,
    text="Examinar",
    command=lambda: examinar_carpeta(carpeta2)
).grid(row=3, column=1)

ttk.Button(
    marco_controles,
    text="Comparar",
    style="Accent.TButton",
    command=comparar,
    width=20
).grid(row=4, column=0, pady=10, sticky="w")

marco_resultado = ttk.Frame(ventana, padding=10)
marco_resultado.pack(fill="both", expand=True)

resultado = tk.Text(marco_resultado, wrap="none")
resultado.pack(side="left", fill="both", expand=True)

barra = ttk.Scrollbar(
    marco_resultado,
    orient="vertical",
    command=resultado.yview
)
barra.pack(side="right", fill="y")
resultado.configure(yscrollcommand=barra.set)

ventana.mainloop()
