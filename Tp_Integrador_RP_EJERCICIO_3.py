""" Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”
Contexto
Hay 2 días de atención: Lunes y Martes. Cada día tiene cupos fijos:
• Lunes: 4 turnos
• Martes: 3 turnos
Reglas
1. Pedir nombre del operador (solo letras).
2. Menú repetitivo hasta salir:
1. Reservar turno
2. Cancelar turno (por nombre)
3. Ver agenda del día
4. Ver resumen general
5. Cerrar sistema
3. Reservar:
o Elegir día (1=Lunes, 2=Martes).
o Pedir nombre del paciente (solo letras).
o Verificar que no esté repetido en ese día (comparando con las variables ya cargadas).
o Guardar en el primer espacio libre (ej. lunes1, lunes2…).
4. Cancelar:
o Elegir día.
o Pedir nombre del paciente (solo letras).
o Si existe, cancelar y dejar el espacio vacío ("").
5. Ver agenda del día:
4
Programación 1
TECNICATURA UNIVERSITARIA
EN PROGRAMACIÓN
o Mostrar los turnos del día en orden (Turno 1..N), indicando “(libre)” si está vacío.
6. Resumen general:
o Turnos ocupados y disponibles por día.
o Día con más turnos (o empate).
Restricciones
• ❌ No listas, no diccionarios, no sets, no tuplas.
• ✅ Se permite usar "" como “vacío”.
• ✅ Validaciones con .isalpha() y .isdigit() (sin try/except)."""

print("\nEjercicio 3 - Agenda de Turnos")

operador = input("Ingrese nombre del operador: ")
while operador.isalpha() != True:
    operador = input("Error... Ingrese nombre del operador (solo letras): ")

lunes1 = ""
lunes2 = ""
lunes3= ""
lunes4 = ""

martes1 = ""
martes2= ""
martes3= ""


while True:
    print("\n1)Reservar Turno")
    print("2) Cancelar Turno")
    print("3) Ver agenda del dia")
    print("4) Ver Resumen")
    print("5) Salir")

    opcion = input("Opción: ")

    while opcion.isdigit() !=  True:
        opcion = input("Error en la opcion... Eliga una opcion correcta: ")

    opcion = int(opcion)

    while opcion < 1 or opcion > 5:
        opcion = int(input("Error... La opción ingresada es inválida: "))

    if opcion == 1:
        dia = input("\nDía \t1-Lunes \t2-Martes: ")
        while (dia.isdigit() != True) and (dia!=1 and dia !=2):
            print("Error ingrese datos validos 1 o 2")
            dia = input("\nDía \t1-Lunes \t2-Martes: ")

        dia= int(dia)

        nombre= input("Nombre paciente: ")

        while nombre.isalpha() != True:
            nombre = input("Error... Ingrese su nombre(solo letras): ")

        if dia ==1:
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Error el turno ya existe")

            else:
                if lunes1 == "":
                    lunes1 = nombre
                    print(f"Su turno ha sido reservado...{nombre}")
                elif lunes2 == "":
                    lunes2 = nombre
                    print(f"Su turno ha sido reservado...{nombre}")
                elif lunes3 == "":
                    lunes3 = nombre
                    print(f"Su turno ha sido reservado...{nombre}")
                elif lunes4 == "":
                    lunes4 = nombre
                    print(f"Su turno ha sido reservado...{nombre}")
                else:
                    print("No hay mas turnos disponibles")
        
        else:
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Error el turno ya existe")
            else:
                if martes1 == "":
                    martes1 = nombre
                    print(f"Su turno ha sido reservado... {nombre}")
                elif martes2 == "":
                    martes2 = nombre
                    print(f"Su turno ha sido reservado... {nombre}")
                elif martes3 == "":
                    martes3 = nombre
                    print(f"Su turno ha sido reservado... {nombre}")
                else:
                    print("No hay mas turnos disponibles")

    elif opcion == 2:
        dia = int(input("\nDía \t1-Lunes \t2-Martes: "))

        nombre = input("Ingrese su nombre para cancelar el turno: ")

        while nombre.isalpha() != True:
            nombre = input("Error... Ingrese su nombre para cancelar el turno(solo letras): ")
        
        if dia == 1:
            if nombre == lunes1:
                lunes1 = ""
                print(f"Su turno ha sido CANCELADO... {nombre}")
            elif nombre == lunes2:
                lunes2 = ""
                print(f"Su turno ha sido CANCELADO... {nombre}")
            elif nombre == lunes3:
                lunes3 = ""
                print(f"Su turno ha sido CANCELADO... {nombre}")
            elif nombre == lunes4:
                lunes4 = ""
                print(f"Su turno ha sido CANCELADO... {nombre}")
            else:
                print("No se encontro su nombre en la agenda de turnos")
            
        else:
            if nombre == martes1:
                martes1 = ""
                print(f"Su turno ha sido CANCELADO... {nombre}")
            elif nombre == martes2:
                martes2 = ""
                print(f"Su turno ha sido CANCELADO... {nombre}")
            elif nombre == martes3:
                martes3 = "" 
                print(f"Su turno ha sido CANCELADO... {nombre}")
            else:
                print("No se encontro su nombre en la agenda de turnos")
    
    elif opcion == 3:
        dia = int(input("Día (1=Lunes, 2=Martes): "))

        if dia == 1:
            print("\nLunes:")
            print("1:", lunes1 if lunes1 != "" else "(libre)")
            print("2:", lunes2 if lunes2 != "" else "(libre)")
            print("3:", lunes3 if lunes3 != "" else "(libre)")
            print("4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("\nMartes:")
            print("1:", martes1 if martes1 != "" else "(libre)")
            print("2:", martes2 if martes2 != "" else "(libre)")
            print("3:", martes3 if martes3 != "" else "(libre)")

    elif opcion == 4:
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print("\nTurnos")
        print("Lunes - Ocupados:", ocupados_lunes, "Disponibles:", 4 - ocupados_lunes)
        print("Martes - Ocupados:", ocupados_martes, "Disponibles:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Cantidad de turnos iguales")

    elif opcion == 5:
        print("Saliste de la Agenda de turnos.")
        break