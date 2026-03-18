def buscar (lista: list, num: int):
    primero = 0
    ultimo = len(lista) -1
    
    while primero <= ultimo:
        medio = (primero + ultimo)//2
        if lista[medio] == num:
            return f"el numero esta en el indice: {medio}"
        elif lista[medio] < num:
            primero = medio +1
        else:
            ultimo = medio -1
    return "el numero que esta buscando no esta en la lista"

seguir = True
while(seguir):
    try: 
        numero = int(input("ingrese el numero que desea buscar: "))
        print(buscar([1,2,3,4,5,6,7,8,9,10], numero))
    
    except:
        print("invalido, por favor intenta de nuevo: ")
        continue

    verdadero = True
    while(verdadero):
        salir = input("si desea salir ingrese salir o si desea continuar ingrese continuar o c: ").lower().strip()
        if salir in ["salir", "s"]:
            seguir = False
            verdadero = False
        elif salir in ["continuar", "c"]:
            verdadero = False
        else:
            print("ingrese una opcion valida")
            continue
            