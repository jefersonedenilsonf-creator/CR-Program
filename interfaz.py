import tkinter as tk
from tkinter import filedialog, messagebox

from comparar_carpetas import comparar_carpetas

ventana = tk.Tk()
ventana.title("Comparador de archivos en carpetas")
ventana.geometry("700x500")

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


marco = tk.Frame(ventana, padx=10, pady=10)
marco.pack(fill="x")

tk.Label(marco, text="Carpeta 1").grid(
    row=0, column=0, sticky="w", pady=5
)
entrada1 = tk.Entry(marco, textvariable=carpeta1, width=70)
entrada1.grid(row=1, column=0, padx=5)
tk.Button(
    marco,
    text="Examinar",
    command=lambda: examinar_carpeta(carpeta1)
).grid(row=1, column=1)

tk.Label(marco, text="Carpeta 2").grid(
    row=2, column=0, sticky="w", pady=5
)
entrada2 = tk.Entry(marco, textvariable=carpeta2, width=70)
entrada2.grid(row=3, column=0, padx=5)
tk.Button(
    marco,
    text="Examinar",
    command=lambda: examinar_carpeta(carpeta2)
).grid(row=3, column=1)

tk.Button(
    marco,
    text="Comparar",
    command=comparar,
    width=20
).grid(row=4, column=0, pady=10, sticky="w")

marco_resultado = tk.Frame(ventana, padx=10, pady=10)
marco_resultado.pack(fill="both", expand=True)

resultado = tk.Text(marco_resultado, wrap="none")
resultado.pack(side="left", fill="both", expand=True)

barra = tk.Scrollbar(
    marco_resultado,
    orient="vertical",
    command=resultado.yview
)
barra.pack(side="right", fill="y")
resultado.configure(yscrollcommand=barra.set)

ventana.mainloop()
