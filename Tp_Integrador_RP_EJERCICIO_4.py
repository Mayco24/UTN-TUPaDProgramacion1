""" """
print("\nEjercicio 4 - Escape Room: La Bóveda")


energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0  


agente = input("Ingrese el nombre del agente: ")
while agente.isalpha() != True:
    agente = input("Error.... Ingrese el nombre del agente (solo letras): ")


while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    print("\n--- ESTADO ---")
    print("Energía:", energia, " Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", alarma)

    
    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado por alarma. PERDISTE.")
        break

    print("\n1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Eliga una Opción: ")

    while (opcion.isdigit() != True) and (opcion < 1 or opcion > 3):
        opcion = input("Error... Solo ingresar números... Ingrese una Opcion: ")

    opcion = int(opcion)

    # 1️⃣ FORZAR
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1


        if racha_forzar == 3:
            alarma = True
            print("La cerradura se trabó.... Alarma activada.")
        else:

            if energia < 40:
                riesgo = input("Riesgo! Ingrese Opción (1-3): ")

                while riesgo.isdigit() != True:
                    riesgo = input("Error... solo ingresar numeros... Ingrese Opción (1-3): ")

                riesgo = int(riesgo)

                while riesgo < 1 or riesgo > 3:
                    riesgo = int(input("Error... solo ingresar numeros... Ingrese Opción (1-3): "))

                if riesgo == 3:
                    alarma = True
                    print("Alarma activada!")

            if alarma == False:
                cerraduras_abiertas += 1
                print("Cerradura abierta!")

    # 2️⃣ HACKEAR
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        for i in range(4):
            print("Hackeando paso", i+1)
            codigo_parcial += "A"

        print("Código parcial:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Cerradura abierta automáticamente!")

    # 3️⃣ DESCANSAR
    elif opcion == 3:
        energia += 15
        tiempo -= 1
        racha_forzar = 0

        if energia > 100:
            energia = 100

        if alarma == True:
            energia -= 10
            print("Alarma activa: perdés energía extra.")

# RESULTADO FINAL
if cerraduras_abiertas == 3:
    print("\nVICTORIA! Abriste la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("\nDERROTA: te quedaste sin recursos.")