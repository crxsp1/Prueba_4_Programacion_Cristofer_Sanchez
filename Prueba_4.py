def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("====================================")

def solicitar_opcion():
    try:
        opcion = int(input("Seleccione una opción: "))
        return opcion
    except ValueError:
        return 0

def agregar_estudiante(lista_estudiantes):
    print("\n--- Registrar Nuevo Estudiante ---")
    nombre = input("Ingrese nombre completo: ").strip()
    if nombre == "":
        print("Error: El nombre no puede estar vacío ni ser solo espacios.")
        return
    
    try:
        edad = int(input("Ingrese edad: "))
        if edad <= 0:
            print("Error: La edad debe ser un número entero mayor que cero.")
            return
    except ValueError:
        print("Error: La edad debe ser un número entero válido.")
        return  
        
    try:    
        nota = float(input("Ingrese nota (1.0 - 7.0): "))
        if nota < 1.0 or nota > 7.0:
            print("Error: La nota debe ser un número decimal entre 1.0 y 7.0.")
            return
    except ValueError:
        print("Error: La nota debe ser un número decimal válido.")
        return

    nuevo_estudiante = {
        "nombre": nombre,   
        "edad": edad,
        "nota": nota,
        "aprobado": False
    }

    lista_estudiantes.append(nuevo_estudiante)
    print(f"Estudiante '{nombre}' registrado exitosamente.")

def buscar_estudiante(lista_estudiantes, nombre_buscar):
    for i in range(len(lista_estudiantes)):
        if lista_estudiantes[i]["nombre"].lower() == nombre_buscar.lower():
            return i
    return -1

def eliminar_estudiante(lista_estudiantes):
    print("\n--- Eliminar Estudiante ---")
    nombre_eliminar = input("Ingrese el nombre del estudiante a eliminar: ").strip()
    posicion = buscar_estudiante(lista_estudiantes, nombre_eliminar)
    if posicion != -1:
        eliminado = lista_estudiantes.pop(posicion)
        print(f"Estudiante '{eliminado['nombre']}' ha sido eliminado correctamente.")
    else:
        print(f"El estudiante '{nombre_eliminar}' no se encuentra registrado.")

def actualizar_estados(lista_estudiantes):
    for estudiante in lista_estudiantes:
        if estudiante["nota"] >= 4.0:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False

def mostrar_estudiantes(lista_estudiantes):
    if not lista_estudiantes:
        print("\nNo hay estudiantes registrados en el sistema.")
        return
        
    actualizar_estados(lista_estudiantes)
    print("\n=== LISTA DE ESTUDIANTES ===")
    for estudiante in lista_estudiantes:
        estado_texto = "APROBADO" if estudiante["aprobado"] else "REPROBADO"
        print(f"Nombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']:.1f}")
        print(f"Estado: {estado_texto}")
        print("*" * 35)

def programa_principal():
    lista_estudiantes = []
    while True:
        mostrar_menu()
        opcion = solicitar_opcion()
        
        if opcion == 1:
            agregar_estudiante(lista_estudiantes)
        elif opcion == 2:
            print("\n--- Buscar Estudiante ---")
            nombre_buscar = input("Ingrese el nombre a buscar: ").strip()
            posicion = buscar_estudiante(lista_estudiantes, nombre_buscar)
            if posicion != -1:
                est = lista_estudiantes[posicion]
                estado_texto = "APROBADO" if est["aprobado"] else "REPROBADO"
                print("\nEstudiante encontrado:")
                print(f"Nombre: {est['nombre']} | Edad: {est['edad']} | Nota: {est['nota']:.1f} | Estado: {estado_texto}")
            else:
                print("Estudiante no encontrado.")
        elif opcion == 3:
            eliminar_estudiante(lista_estudiantes)
        elif opcion == 4:
            actualizar_estados(lista_estudiantes)
            print("\nEstados actualizados correctamente para todos los estudiantes.")
        elif opcion == 5:
            mostrar_estudiantes(lista_estudiantes)
        elif opcion == 6:
            print('\n"Gracias por usar el sistema. Vuelva Pronto"')
            break
        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    programa_principal()
