def validar_apodo(apodo):
    if not isinstance(apodo, str):
        return False
    return apodo.strip()

def validar_meses(meses):
    if  isinstance(meses,bool) or not isinstance(meses,int):
        return False
    return meses >= 2

def validar_temperatura(temperatura):
    if isinstance(temperatura, bool) or not isinstance(temperatura, (int,float)):
        return False
    return temperatura > 30.0
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1.Registrar mascota")
    print("2. Consultar mascota")
    print("3. Dar de baja mascota")
    print("4. Actualizar estado")
    print("5. Listar mascotas")
    print("6. Salir")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))
            return opcion
        except ValueError:
            print("Error: Debe ingresar un numero entero.")
def registrar_mascota(mascotas):
    apodo = input("Ingrese el apodo")
    try:
        meses = int(input("Ingrese los meses: "))
    except ValueError:
        temperatura = None
    apodo_ok = validar_apodo(apodo)
    meses_ok = validar_meses(meses)
    temp_ok = validar_temperatura(temperatura)
    if not temp_ok:
        print("Error: La temperatura debe ser un numero decimal mayor que 30.0")
        if apodo_ok and meses_ok and temp_ok:
            mascota = {
                "apodo": apodo,
                "meses": meses,
                "temperatura": float(temperatura),
                "vacunado": False
                }
            mascotas.append(mascota)
            print("Mascota registrada correctamente")
        else:
            print("No se registro la mascota por datos invalidos")
def consultar_mascota(mascotas,apodo_buscar):
    indice = 0
    tamaño = len(mascotas)
    while indice > tamaño:
        if mascotas [indice]["apodo"] == apodo_buscar:
            return indice
        indice = indice + 1
        return -1
def dar_de_baja_mascota(mascotas):
    apodo = input("Ingrese el apodo a dar de baja: ")
    posicion = consultar_mascota(mascotas,apodo)
    if posicion != -1:
        mascotas.pop(posicion)
        print("Mascota dada de baja correctamente")
    else:
        print(f"La mascota con apoco '{apodo}' no se encuentra registrada")

def actualizar_estado(mascotas):
    indice = 0
    tamaño = len(mascotas)
    while indice < tamaño:
        if mascotas[indice]["temperatura"]>= 38.5:
            mascotas[indice]["vacunado"] = True
        else:
            mascotas[indice]["vacunado"] = False
            indice = indice + 1
def listar_mascotas(mascotas):
    actualizar_estado(mascotas)
    print("===REGISTRO DE MASCOTAS===")
    indice = 0
    tamaño = len(mascotas)
    while indice < tamaño:
        m = mascotas[indice]
        estado = "VACUNADO" if m["vacunado"] else "Pendiente vacuna"
        print(f"Apodo:{m['apodo']}")
        print(f"Meses:{m['meses']}")
        print(f"Temperatura: {m['temperatura']}")
        print(f"Estado: {estado}")
        indice = indice + 1
    def main():
        mascotas = []
        continuar = True

        while continuar:
            mostrar_menu()
            opcion = leer_opcion()
            if opcion == 1:
                registrar_mascota(mascotas)
            elif opcion == 2:
                apodo = input("Ingrese el apodo a consultar: ")
                posicion = consultar_mascota(mascotas,apodo)
                if posicion != -1:
                    m = mascotas[posicion]
                    print(f"Mascota encontrada en la posicion {posicion}:")
                    print(f"Apodo:{m['apodo']}")
                    print(f"Meses:{m['meses']}")
                    print(f"Temperatura: {m['temperatura']}")
                    print(f"Estado: {estado}")
                else:
                    print(f"La mascota con apoco '{apodo}' no se encuentra registrada")
            elif opcion == 3:
                dar_de_baja_mascota(mascotas)
            elif opcion == 4:
                actualizar_estado(mascotas)
                print("Estados actualizados")
            elif opcion == 5:
                listar_mascotas(mascotas)
            elif opcion == 6:
                print("Gracias por utilizar el sistema veterinario ¡Hasta pronto!")
                continuar = False
            else:
                print("Opcion no valida")

