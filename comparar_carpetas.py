import os
import sys
import hashlib

if len(sys.argv) != 3:
    print("Error: Verificar que sean 2 carpetas para comparar o que esten bien escritas")
    sys.exit()

carpeta1 = sys.argv[1]
carpeta2 = sys.argv[2]


def listar(carpeta):

    archivos = []
    for nombre in os.listdir(carpeta):
        if nombre.lower().endswith((".json", ".pdf")):
            archivos.append(nombre)
    return sorted(archivos)


def calcular_hash(ruta):

    sha = hashlib.sha256()
    with open(ruta, "rb") as f:
        sha.update(f.read())
    return sha.hexdigest()


archivos1 = listar(carpeta1)
archivos2 = listar(carpeta2)

hashes1 = {}
for a in archivos1:
    hashes1[a] = calcular_hash(os.path.join(carpeta1, a))

hashes2 = {}
for a in archivos2:
    hashes2[a] = calcular_hash(os.path.join(carpeta2, a))

print("=== Carpeta 1:", carpeta1, "===")
for a in archivos1:
    print(hashes1[a][:16], a)

print("\n=== Carpeta 2:", carpeta2, "===")
for a in archivos2:
    print(hashes2[a][:16], a)


print("\n=== Resultado ===")
iguales = 0
diferentes = 0

for a in archivos1:
    if a in hashes2:
        if hashes1[a] == hashes2[a]:
            iguales += 1
            print("IGUAL      ", a)
        else:
            diferentes += 1
            print("DIFERENTE  ", a)
            print("     carpeta 1:", hashes1[a][:16])
            print("     carpeta 2:", hashes2[a][:16])
    else:
        print("SOLO EN 1  ", a)

for a in archivos2:
    if a not in hashes1:
        print("SOLO EN 2  ", a)

print("\nIguales:", iguales, "| Diferentes:", diferentes)
