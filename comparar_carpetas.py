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
    archivos_que_son_iguales = 0
    archivos_que_solo_existen_en_la_carpeta_1 = 0
    archivos_que_solo_existen_en_la_carpeta_2 = 0
    pendientes_1 = set(archivos1)
    pendientes_2 = set(archivos2)

    if not archivos1 and not archivos2:
        resultado.append("No se encontraron archivos .json o .pdf en las carpetas.")

    hashes_compartidos = set(hashes1.values()) & set(hashes2.values())
    for hash_archivo in sorted(hashes_compartidos):
        nombres_1 = [
            nombre for nombre in archivos1
            if nombre in pendientes_1 and hashes1[nombre] == hash_archivo
        ]
        nombres_2 = [
            nombre for nombre in archivos2
            if nombre in pendientes_2 and hashes2[nombre] == hash_archivo
        ]
        for nombre_1, nombre_2 in zip(nombres_1, nombres_2):
            archivos_que_son_iguales += 1
            pendientes_1.remove(nombre_1)
            pendientes_2.remove(nombre_2)
            resultado.append(
                "IGUAL      carpeta 1: " + nombre_1
                + " | carpeta 2: " + nombre_2
            )

    for nombre in archivos1:
        if nombre not in pendientes_1:
            continue
        if nombre in pendientes_2:
            pendientes_1.remove(nombre)
            pendientes_2.remove(nombre)
        else:
            archivos_que_solo_existen_en_la_carpeta_1 += 1
            pendientes_1.remove(nombre)
            resultado.append("SOLO EXISTE EN LA CARPETA 1: " + nombre)

    for nombre in archivos2:
        if nombre in pendientes_2:
            archivos_que_solo_existen_en_la_carpeta_2 += 1
            pendientes_2.remove(nombre)
            resultado.append("SOLO EXISTE EN LA CARPETA 2: " + nombre)

    resultado.append("")
    resultado.append(
        "Archivos que son iguales: " + str(archivos_que_son_iguales)
        + " | Archivos que solo existen en la carpeta 1: " + str(archivos_que_solo_existen_en_la_carpeta_1)
        + " | Archivos que solo existen en la carpeta 2: " + str(archivos_que_solo_existen_en_la_carpeta_2)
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
