from funciones_del_juego import *
bandera = True

while bandera:
    menu()

    respuesta = input("Elija una opcion: ")
    respuesta = respuesta_jugador(respuesta)
    
    if respuesta == "1":
        jugar()

    elif respuesta == "2":
        mostrar_score_ascendente()

    else:
        print("Eligio no jugar. HASTA LUEGO")
        bandera = False
