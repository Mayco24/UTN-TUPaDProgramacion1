"""Ejercicio 2 — “Acceso al Campus y Menú Seguro”
Objetivo: Login con intentos + menú de acciones con validación estricta.
Requisitos
1. Definir credenciales fijas en el código:
o usuario correcto: "alumno"
o clave correcta: "python123"
2. Permitir máximo 3 intentos para ingresar usuario y clave.
3. Si falla 3 veces: mostrar “Cuenta bloqueada” y terminar.
4. Si ingresa bien: mostrar un menú repetitivo (usar while) hasta elegir salir:
1. Ver estado de inscripción (mostrar “Inscripto”)
2. Cambiar clave (pedir nueva clave y confirmación; deben coincidir)
3. Mostrar mensaje motivacional (1 frase)
4. Salir
5. Validación del menú:
o Debe ser número (.isdigit())
o Debe estar entre 1 y 4
Cambio de clave
• La nueva clave debe tener mínimo 6 caracteres (validar con len()), si no, rechazar."""
import getpass

print("\nEjercicio 2 - Acceso al Campus y Menú Seguro")

usuario_correcto = "alumno"
clave_correcta= "python123"

intentos = 1
acceso = False

while intentos <=3 and acceso == False:
    print(f"Intento {intentos}/3")
    
    usuario = input("Ingrese Usuario: ")
    clave = getpass.getpass("Ingrese su Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso permitido")
        acceso = True
        break
    else:
        print("Error Credenciales invalidas.")
        intentos += 1

if acceso == False:
    print("Cuenta bloqueada.")


while acceso == True:
    print("\n1) Estado " \
    "\n2) Cambiar clave " \
    "\n3) Mensaje " \
    "\n4) Salir")

    opcion = input("Opción: ")

    while opcion.isdigit() != True:
        opcion = input("Error... ingrese un número correcto: ")

    opcion = int(opcion)

    while opcion < 1 or opcion > 4:
        opcion = int(input("Error... ingrese opcion correcta: "))

    # OPCIONES
    if opcion == 1:
        print("Inscripto")

    elif opcion == 2:
        nueva = input("Nueva clave: ")
        
        while len(nueva) < 6:
            nueva = input("Error... Ingrese caracter mínimo de 6 : ")

        confirmacion = input("Confirmar clave: ")

        while nueva != confirmacion:
            confirmacion = input("Error... Su clave no coincide. Confirmar clave: ")

        clave_correcta = nueva
        print("Clave cambiada correctamente.")

    elif opcion == 3:
        print("Seguí así, vas a lograrlo...!!!")

    elif opcion == 4:
        print("Saliendo del programa...")
        break
