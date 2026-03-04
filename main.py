from clases import Persona, Espacio
import Modulo_utils
import random

uax = Espacio("Universidad Alfonso X", (20, 26))

p1 = Persona("Johan", 2005, "@pepe_pepinillo", uax, [2, 14], 1)
p2 = Persona("Sara Lucia Nieto Lovaton", 2007, "@harinatodouso_", uax, [5, 3], 1)
p3 = Persona("Nikole", 2006, "@nforster0", uax, [10, 7], 1)
p4 = Persona("Juanito", 2004, "@JuanitoTheBest", uax, [15, 4], 1)

personas = [p1, p2, p3, p4]

step = 0
def hacer_step():
    global step
    step += 1
    print("~~~~~STEP", step, "~~~~~")

    for p in personas:
        if p.espacio == uax:
            p.mover()

    for i in range(len(personas)):
        for j in range(i + 1, len(personas)):
            a = personas[i]
            b = personas[j]

            if a.espacio !=uax or b.espacio !=uax:
                continue

            if Modulo_utils.misma_posicion(a, b):
                print("Se cae uno encima del otro por accidente y empieza el drama...")
                if random.random() < 0.5:
                    a.discutir()
                    b.mirar_mal()
                else:
                    b.discutir()
                    a.mirar_mal()

            elif Modulo_utils.adyacentes(a, b):
                print("Se quedan esperando el ascensor y terminan hablando...")
                if random.random()<0.30:
                    a.pedir_insta()
                    b.dar_insta()
                else:
                    b.pedir_insta()
                    a.dar_insta()


    for p in personas:
        if p.espacio == uax and random.random() < 0.10:   
            print(p.nombre, "se va a la cafetería y sale del espacio.")
            p.salir_del_espacio()

    for p in personas:
        if p.espacio != uax:
            continue

        cercanas = Modulo_utils.obtener_personas_cercanas(p, uax, 3)
        nombres = [x.nombre for x in cercanas]

        if len(nombres) == 0:
            print("No hay personas cerca de", p.nombre)
        else:
            print("Personas cerca de", p.nombre, ":", nombres)

        cercana = Modulo_utils.calcular_persona_mas_cercana(p, uax)
        if cercana is not None:
            print("La persona mas cercana a", p.nombre, "es", cercana.nombre)

    print("Posiciones actuales:")
    for p in personas:
        if p.espacio == uax:
            print(p.donde())
    if Modulo_utils.contar_personas(uax)==0:
        print("Ya no queda nadie en la UAX. La simulacion ha terminado.")
        return False
    return True
        

def menu():
    print(""" ~~ MENU UAX ESPACIO ~~~
          1.) Dar un paso
          2.) Listar personas en UAX
          3.) Buscar persona por nombre
          4.) Mover persona a (x,y)
          5.) Eliminar persona
          6.) Salir""")
    
while True:
    menu()
    opcion = input("Elige una Opcion:")

    if opcion == "1":
        hacer_step()

    elif opcion == "2":
        print("Personas en UAX:")
        uax.listar_personas()


    elif opcion == "3":
        nombre = input("Nombre a buscar: ")
        p = uax.buscar_persona_por_nombre(nombre)
        if p is None:
            print(nombre, "No se encuentra en la UAX")
        else:
            print("Encontrado:", p.donde())


    elif opcion == "4":
        nombre = input("Nombre de la persona: ")
        p = uax.buscar_persona_por_nombre(nombre)
        if p is None:
            print("No se encontró a", nombre)

        else:
            x = int(input("Nuevo x: "))
            y = int(input("Nuevo y: "))
            p.mover_a(x, y)
            print("Movido:", p.donde())


    elif opcion == "5":
        nombre = input("Nombre de la persona a eliminar: ")
        p = uax.buscar_persona_por_nombre(nombre)
        if p is None:
            print("No se encontró a", nombre)

        else:
            p.salir_del_espacio()
            print(nombre, "ya no está en UAX.")


    elif opcion == "6":
        print("Saliendo...")
        break

    else:
        print("Opcion no valida.")







