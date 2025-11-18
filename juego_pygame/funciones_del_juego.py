import random
from preguntas import *
from copy import deepcopy

def menu():
    print("1) Jugar")
    print("2) Ver puntajes")
    print("3) Salir")
    
    
    
def respuesta_jugador(respuesta) -> str:
    while respuesta != "1" and respuesta != "2" and respuesta != "3":
        respuesta = input("ERROR: elija una opcion (1, 2, 3): ")
    return respuesta 

 
 
def jugar():
    
    nombre = pedir_nombre()
                    
    tablero = [0, 1, -1, 0, 1, -1, 0, 1, -1, 0, 1, 0, 1, 0, 1]
    puntaje_inicial = 15000
    posicion = 0 
    preguntas_disponibles = deepcopy(preguntas)

    corriendo = True
    while corriendo:
        input("\nPresiona Enter para tirar el dado...")
        dado = random.randint(1,6)
        print("Salió el número:", dado)
        posicion = mover_jugador(posicion, dado, tablero)
        print("Caíste en el casillero", posicion)
            
        puntaje_inicial = posicion_puntaje_tablero(tablero, posicion, puntaje_inicial, preguntas_disponibles)
                        
        print("Puntaje actual:", puntaje_inicial)
            
        if posicion == len(tablero) -1 :
            print("Llegaste al final del tablero! ")
            print("Puntaje final: ", puntaje_inicial)
            guardar_score(nombre, puntaje_inicial)
            corriendo = False

        if puntaje_inicial <= 0:
            print("Fin del juego, se ha quedado sin puntos")
            guardar_score(nombre, puntaje_inicial)
            corriendo = False



def pedir_nombre():
    nombre = input("Ingrese nombre: ")
    while validar_nombre(nombre) == False:
        print("Error: el nombre solo puede contener letras.")
        nombre = input("Ingrese nombre nuevamente: ")
    return nombre
     
     
               
def validar_nombre(nombre:str) -> bool:
    es_valido = True
    
    for letra in nombre: 
        letra = ord(letra)
        if (letra < 65 or letra > 90) and (letra < 97 or letra > 122):
            es_valido = False
    return es_valido



def mover_jugador(posicion:int, dado:int, tablero:list) -> int:
    posicion += dado
    
    if posicion >= len(tablero) - 1: #En caso de que el jugador supere el limite del tablero
        posicion = len(tablero) - 1  #Al jugador lo dejamos en el ultimo casillero
        
    return posicion



def suma_resta_puntaje(puntaje_inicial:int, cantidad:int, operacion:str) -> int:
    if (operacion == "sumar" or operacion == "restar"):
        resultado = puntaje_inicial + cantidad
        return resultado
    


def posicion_puntaje_tablero(tablero:list, posicion:int, puntaje_inicial:int, preguntas_disponibles:list) -> int:
    
    casillero = tablero[posicion]

    if casillero == 1:
        print("Sumaste 3000 puntos")
        puntaje_inicial = suma_resta_puntaje(puntaje_inicial, 3000, "sumar")

    elif casillero == -1:
        print("Restaste 3000 puntos")
        puntaje_inicial = suma_resta_puntaje(puntaje_inicial, -3000, "restar")

    elif casillero == 0:
            if len(preguntas_disponibles) == 0:
                print("No quedan más preguntas de trivia.")
            else:
                print("TRIVIA")
                pregunta = pregunta_al_azar(preguntas_disponibles)
                respuesta = input("Elija una respuesta (a/b/c): ")
                puntaje_inicial = verificar_respuesta(pregunta, respuesta, puntaje_inicial)

    return puntaje_inicial
    
   
    
def pregunta_al_azar(preguntas_disponibles:list):
    
    pregunta = random.choice(preguntas_disponibles)
    preguntas_disponibles.remove(pregunta) #Elimina la pregunta para que no se repita otra vez
    
    print(pregunta["pregunta"])
    print("a)", pregunta["respuesta_a"])
    print("b)", pregunta["respuesta_b"])
    print("c)", pregunta["respuesta_c"])
    
    return pregunta
    
    
       
def verificar_respuesta(pregunta, respuesta, puntaje) -> int:
    if respuesta == pregunta["respuesta_correcta"]:
        print("Respuesta correcta, sumas 3000 puntos")
        return suma_resta_puntaje(puntaje, 3000, "sumar")
    else:
        print("Respuesta Incorrecta, restaste 3000 puntos")
        print("La respuesta correcta era la",pregunta["respuesta_correcta"])
        return suma_resta_puntaje(puntaje, -3000, "restar")
    
      
        
def guardar_score(nombre, puntaje):
    with open("score.csv", "a") as archivo:
        archivo.write(nombre +"="+ str(puntaje) + "\n")
       


def encabezado():
    linea = "-"*31
    print("SCORES")
    print("|{:<20}|{:<8}|".format("Nombre", "Puntaje"))
    print(linea)
    
    

def ordenamiento_ascendente(lista_nombres:list, lista_puntajes:list):
    for i in range(len(lista_puntajes)-1):
        for j in range(i+1, len(lista_puntajes)):
            if lista_puntajes[i] > lista_puntajes[j]:
                
                aux_puntajes = lista_puntajes[i]
                lista_puntajes[i] = lista_puntajes[j]
                lista_puntajes[j] = aux_puntajes
                
                aux_nombres = lista_nombres[i]
                lista_nombres[i] = lista_nombres[j]
                lista_nombres[j] = aux_nombres
       
                    

def lista_nombres_puntajes(lista_nombres:list, lista_puntajes:list):
    for i in range(len(lista_nombres)):
        print("|{:<20}|{:<8}|".format(lista_nombres[i], lista_puntajes[i]))
        
        
        
def mostrar_score_ascendente(): 
    
    encabezado()
    
    lista_nombres = []
    lista_puntajes = []
    
    with open("score.csv", "r") as archivo:
        for codigo in archivo:
            nombre_puntaje = codigo.split("=")
            
            nombre = nombre_puntaje[0]
            puntaje = int(nombre_puntaje[1])
    
            lista_nombres.append(nombre)
            lista_puntajes.append(puntaje)
            
    ordenamiento_ascendente(lista_nombres, lista_puntajes)
    
    lista_nombres_puntajes(lista_nombres, lista_puntajes)
    