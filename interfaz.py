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
ventana_resultados = None

nombres_categorias = {
    "IGUAL": "Archivos iguales",
    "SOLO EN 1": "Archivos que solo existen en la carpeta 1",
    "SOLO EN 2": "Archivos que solo existen en la carpeta 2",
}

prefijos_categorias = {
    "IGUAL": "IGUAL",
    "SOLO EN 1": "SOLO EXISTE EN LA CARPETA 1:",
    "SOLO EN 2": "SOLO EXISTE EN LA CARPETA 2:",
}


def obtener_archivos_asociados(categoria, archivo, rutas_carpetas):
    if categoria != "IGUAL":
        indice_carpeta = 0 if categoria == "SOLO EN 1" else 1
        return [
            (
                archivo,
                os.path.join(rutas_carpetas[indice_carpeta], archivo),
            )
        ]

    asociados = []
    for elemento in archivo.split(" | "):
        etiqueta, separador, nombre = elemento.partition(": ")
        if not separador:
            raise ValueError("No se pudo identificar el nombre del archivo.")

        if etiqueta == "carpeta 1":
            indice_carpeta = 0
        elif etiqueta == "carpeta 2":
            indice_carpeta = 1
        else:
            raise ValueError("No se pudo identificar la carpeta del archivo.")

        asociados.append(
            (nombre, os.path.join(rutas_carpetas[indice_carpeta], nombre))
        )

    return asociados


def ver_archivos(categoria, archivos, rutas_carpetas):
    detalle = tk.Toplevel(ventana_resultados)
    detalle.title(nombres_categorias[categoria])
    detalle.geometry("720x350")
    detalle.transient(ventana_resultados)
    detalle.configure(background="#1b2f62")

    ttk.Label(
        detalle,
        text="{}: {}".format(nombres_categorias[categoria], len(archivos)),
        wraplength=680,
    ).pack(anchor="w", padx=10, pady=8)

    marco_lista = ttk.Frame(detalle, padding=(10, 0, 10, 10))
    marco_lista.pack(fill="both", expand=True)

    lista = tk.Listbox(
        marco_lista,
        background="#FFFFFF",
        foreground="#1b2f62",
        selectbackground="#1b2f62",
        selectforeground="#FFFFFF",
        selectmode=tk.EXTENDED,
        font=("Segoe UI", 10),
        relief="solid",
        borderwidth=1,
    )
    lista.pack(side="left", fill="both", expand=True)
    barra = ttk.Scrollbar(
        marco_lista,
        orient="vertical",
        command=lista.yview
    )
    barra.pack(side="right", fill="y")
    lista.configure(yscrollcommand=barra.set)
    if archivos:
        for archivo in archivos:
            lista.insert(tk.END, archivo)
    else:
        lista.insert(tk.END, "No hay archivos en esta categoría.")

    def copiar_nombres():
        seleccionados = lista.curselection()
        if not seleccionados:
            messagebox.showwarning(
                "Sin selección",
                "Selecciona uno o más archivos para copiar sus nombres.",
                parent=detalle,
            )
            return

        nombres = []
        try:
            for indice in seleccionados:
                nombres.extend(
                    nombre
                    for nombre, _ in obtener_archivos_asociados(
                        categoria,
                        archivos[indice],
                        rutas_carpetas,
                    )
                )
        except ValueError as error:
            messagebox.showerror("Error", str(error), parent=detalle)
            return

        detalle.clipboard_clear()
        detalle.clipboard_append("\n".join(nombres))

    def abrir_archivos_seleccionados():
        seleccionados = lista.curselection()
        if not seleccionados:
            messagebox.showwarning(
                "Sin selección",
                "Selecciona uno o más archivos para abrirlos.",
                parent=detalle,
            )
            return

        try:
            for indice in seleccionados:
                for _, ruta in obtener_archivos_asociados(
                    categoria,
                    archivos[indice],
                    rutas_carpetas,
                ):
                    os.startfile(ruta)
        except (OSError, ValueError) as error:
            messagebox.showerror(
                "No se pudo abrir el archivo",
                str(error),
                parent=detalle,
            )

    lista.bind(
        "<Double-Button-1>",
        lambda evento: abrir_archivos_seleccionados(),
    )

    marco_acciones = ttk.Frame(detalle, padding=(10, 0, 10, 10))
    marco_acciones.pack(fill="x")
    estado_acciones = tk.NORMAL if archivos else tk.DISABLED
    ttk.Button(
        marco_acciones,
        text="Copiar nombres",
        command=copiar_nombres,
        state=estado_acciones,
    ).pack(side="right", padx=(5, 0))
    ttk.Button(
        marco_acciones,
        text="Abrir seleccionados",
        command=abrir_archivos_seleccionados,
        state=estado_acciones,
    ).pack(side="right")

    detalle.update_idletasks()
    detalle.lift()


def mostrar_resultados(categorias, rutas_carpetas):
    global ventana_resultados

    if ventana_resultados is not None and ventana_resultados.winfo_exists():
        ventana_resultados.destroy()

    ventana_resultados = tk.Toplevel(ventana)
    ventana_resultados.title("Resultados de comparación")
    ventana_resultados.geometry("680x200")
    ventana_resultados.transient(ventana)
    ventana_resultados.configure(background="#1b2f62")

    marco_resumen = ttk.LabelFrame(
        ventana_resultados,
        text="Resumen",
        padding=10
    )
    marco_resumen.pack(fill="both", expand=True, padx=10, pady=10)

    for fila, categoria in enumerate(nombres_categorias):
        archivos = categorias[categoria]
        ttk.Label(
            marco_resumen,
            text="{}: {}".format(nombres_categorias[categoria], len(archivos))
        ).grid(row=fila, column=0, sticky="w", padx=5, pady=4)
        ttk.Button(
            marco_resumen,
            text="Ver",
            style="Accent.TButton",
            command=lambda c=categoria, a=archivos, r=rutas_carpetas:
                ver_archivos(c, a, r)
        ).grid(row=fila, column=1, padx=5, pady=4)

    marco_resumen.columnconfigure(0, weight=1)
    ventana_resultados.lift()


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

    inventario, separador, resumen = texto.partition("\n=== Resultado ===\n")
    if not separador:
        inventario = texto
        resumen = ""

    resultado.delete("1.0", tk.END)
    resultado.insert("1.0", inventario)

    categorias = {categoria: [] for categoria in nombres_categorias}
    for linea in resumen.splitlines():
        for categoria in categorias:
            prefijo = prefijos_categorias[categoria]
            if linea.startswith(prefijo):
                categorias[categoria].append(
                    linea[len(prefijo):].strip()
                )
                break

    mostrar_resultados(categorias, (ruta1, ruta2))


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
