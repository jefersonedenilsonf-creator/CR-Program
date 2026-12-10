import hashlib
import os
import sys


def listar(carpeta):
    if not os.path.isdir(carpeta):
        raise NotADirectoryError("La carpeta no existe: " + carpeta)

    extensiones = (".json", ".pdf")
    return sorted(
        nombre
        for nombre in os.listdir(carpeta)
        if nombre.lower().endswith(extensiones)
        and os.path.isfile(os.path.join(carpeta, nombre))
    )


def calcular_hash(ruta):
    sha = hashlib.sha256()
    with open(ruta, "rb") as archivo:
        for bloque in iter(lambda: archivo.read(65536), b""):
            sha.update(bloque)
    return sha.hexdigest()


def comparar_carpetas(carpeta1, carpeta2):
    resultado = []
    archivos1 = listar(carpeta1)
    archivos2 = listar(carpeta2)

    hashes1 = {
        nombre: calcular_hash(os.path.join(carpeta1, nombre))
        for nombre in archivos1
    }
    hashes2 = {
        nombre: calcular_hash(os.path.join(carpeta2, nombre))
        for nombre in archivos2
    }

    resultado.append("=== Carpeta 1: " + carpeta1 + " ===")
    for nombre in archivos1:
        resultado.append(hashes1[nombre][:16] + "  " + nombre)

    resultado.append("")
    resultado.append("=== Carpeta 2: " + carpeta2 + " ===")
    for nombre in archivos2:
        resultado.append(hashes2[nombre][:16] + "  " + nombre)

    resultado.append("")
    resultado.append("=== Resultado ===")
    iguales = 0
    diferentes = 0
    solo_en_1 = 0
    solo_en_2 = 0

    if not archivos1 and not archivos2:
        resultado.append("No se encontraron archivos .json o .pdf en las carpetas.")

    for nombre in archivos1:
        if nombre not in hashes2:
            solo_en_1 += 1
            resultado.append("SOLO EN 1  " + nombre)
        elif hashes1[nombre] == hashes2[nombre]:
            iguales += 1
            resultado.append("IGUAL      " + nombre)
        else:
            diferentes += 1
            resultado.append("DIFERENTE  " + nombre)
            resultado.append("     carpeta 1: " + hashes1[nombre][:16])
            resultado.append("     carpeta 2: " + hashes2[nombre][:16])

    for nombre in archivos2:
        if nombre not in hashes1:
            solo_en_2 += 1
            resultado.append("SOLO EN 2  " + nombre)

    resultado.append("")
    resultado.append(
        "Iguales: " + str(iguales)
        + " | Diferentes: " + str(diferentes)
        + " | Solo en carpeta 1: " + str(solo_en_1)
        + " | Solo en carpeta 2: " + str(solo_en_2)
    )
    return "\n".join(resultado)


def main():
    if len(sys.argv) != 3:
        print("Uso: py comparar_carpetas.py <carpeta1> <carpeta2>")
        return 1

    try:
        print(comparar_carpetas(sys.argv[1], sys.argv[2]))
        return 0
    except (OSError, NotADirectoryError) as error:
        print("Error: " + str(error))
        return 1


if __name__ == "__main__":
    sys.exit(main())
