# ==========================================
# 1. FUNCIONES DE VALIDACIÓN (Retornan True/False)
# ==========================================
def validar_nombre(nombre):
    return len(nombre.strip()) >= 2

def validar_minutos(minutos):
    return minutos >= 2

def validar_descargas(descargas):
    return descargas > 0


# ==========================================
# 2. FUNCIONES DEL MENÚ
# ==========================================
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Mostrar canciones")
    print("2. Actualizar populares")
    print("3. Eliminar canción")
    print("4. Buscar canción")
    print("5. Agregar canción")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
            if opcion < 1 or opcion > 6:
                print("Error: La opción debe estar entre 1 y 6.")
        except:
            print("Error: Debe ingresar un número entero válido.")
            opcion = 0
    return opcion


# ==========================================
# 3. FUNCIONES DE OPERACIONES DE LA PLAYLIST
# ==========================================
def actualizar_populares(lista):
    for cancion in lista:
        if cancion["descargas"] > 500:
            cancion["popular"] = True
        else:
            cancion["popular"] = False

def mostrar_canciones(lista):
    actualizar_populares(lista)
    
    if len(lista) == 0:
        print("La playlist está vacía.")
        return

    print("\n=== LISTA DE CANCIONES ===")
    for cancion in lista:
        estado = "POPULAR" if cancion["popular"] else "ESTÁNDAR"
        print(f"Nombre: {cancion['nombre']}")
        print(f"Duración (min): {cancion['minutos']}")
        print(f"Descargas: {cancion['descargas']}")
        print(f"Estado: {estado}")
        print("--------------------------------------------")

def buscar_cancion(lista, nombre_buscar):
    for i in range(len(lista)):
        if lista[i]["nombre"] == nombre_buscar:
            return i
    return -1

def eliminar_cancion(lista):
    nombre = input("Ingrese el nombre de la canción a eliminar: ")
    indice = buscar_cancion(lista, nombre)
    
    if indice != -1:
        lista.pop(indice)
        print(f"La canción '{nombre}' ha sido eliminada.")
    else:
        print(f"La canción '{nombre}' no se encuentra en la playlist.")

def agregar_cancion(lista):
    nombre = input("Ingrese el nombre de la canción: ")
    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío ni tener menos de 2 caracteres.")
        return

    try:
        minutos = int(input("Ingrese la duración en minutos: "))
        if not validar_minutos(minutos):
            print("Error: La duración debe ser un número entero mayor o igual a 2.")
            return

        descargas = int(input("Ingrese la cantidad de descargas: "))
        if not validar_descargas(descargas):
            print("Error: Las descargas deben ser un número entero mayor que 0.")
            return

    except ValueError:
        print("Error: Los minutos y las descargas deben ser números enteros.")
        return

    nueva_cancion = {
        "nombre": nombre,
        "minutos": minutos,
        "descargas": descargas,
        "popular": False
    }
    lista.append(nueva_cancion)
    print(f"Canción '{nombre}' agregada exitosamente.")


# ==========================================
# 4. PROGRAMA PRINCIPAL (MAIN)
# ==========================================
playlist = []
opcion = 0

while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()

    match opcion:
        case 1:
            mostrar_canciones(playlist)
        case 2:
            actualizar_populares(playlist)
            print("Estados de popularidad actualizados.")
        case 3:
            eliminar_cancion(playlist)
        case 4:
            nombre_buscado = input("Ingrese el nombre de la canción a buscar: ")
            pos = buscar_cancion(playlist, nombre_buscado)
            if pos != -1:
                cancion = playlist[pos]
                estado = "POPULAR" if cancion["popular"] else "ESTÁNDAR"
                print(f"\nCanción encontrada en la posición {pos + 1}:")
                print(f"Nombre: {cancion['nombre']} | Duración: {cancion['minutos']} min | Descargas: {cancion['descargas']} | Estado: {estado}")
            else:
                print(f"La canción '{nombre_buscado}' no se encuentra en la playlist.")
        case 5:
            agregar_cancion(playlist)
        case 6:
            print("Gracias por usar el gestor de playlist. ¡Hasta luego!")

    
