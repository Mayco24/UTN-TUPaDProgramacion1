
print("\n--- BIENVENIDO A LA ARENA ---")

# Nombre del Gladiador
nombre = input("Nombre del Gladiador: ")
while nombre.isalpha() != True:
    print("Error... Solo se permiten letras para su nombre Gladiador")
    nombre = input("Nombre del Gladiador: ")

#Variables 
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_jugador = 15
danio_enemigo = 12
turno_jugador = True  

print("\n*** INICIO DEL COMBATE ***")

while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    
    if turno_jugador == True:
        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        
        while opcion.isdigit() != True:
            print("Error... Ingrese opcion válida. ")
            opcion = input("Ingrese Opción (1-2-3): ")

        opcion = int(opcion)

        while opcion < 1 or opcion > 3:
            opcion = int(input("Error... Opción inválida... Ingrese Opción (1-2-3): "))

        
        if opcion == 1:
            danio = danio_jugador

            if vida_enemigo < 20:
                danio = danio * 1.5  
                print("Golpe crítico!!")

            vida_enemigo -= danio
            print(f"Atacaste al enemigo por {danio} de daño!!")

        
        elif opcion == 2:
            print("Inicias una ráfaga de golpes...........!!")

            for i in range(3):
                vida_enemigo -= 5
                print("-- Golpe conectado por 5 de daño --")
        
        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1

                if vida_jugador > 100:
                    vida_jugador = 100

                print("+++ Te curaste 30 HP +++")
            else:
                print("No quedan pociones!!!")
        # Pasa el turno
        turno_jugador = False  

    
    else:
        if vida_enemigo > 0:
            vida_jugador -= danio_enemigo
            print(f"**** El enemigo contraataca por {danio_enemigo} puntos!!!!")
        # Vuelve el turno
        turno_jugador = True  

print("\n- - - - - - - - - FIN DEL COMBATE - - - - - - - -")


if vida_jugador > 0:
    print(f"VICTORIA!!! {nombre} ha ganado la batalla.")
else:
    print("DERROTA!! :(  Has caído en combate....")