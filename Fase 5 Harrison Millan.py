
sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 5],
    ["C003", 120, 6],
    ["C004", 200, 2],
    ["C005", 180, 9],
    ["C006", 250, 10]
]

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

print("INFORME DE COMPROMISO DE CLIENTES")
print("----------------------------------")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente, "- Clasificacion:", clasificacion)
