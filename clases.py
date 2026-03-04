import random 


class Persona:
    def __init__(self, nombre, ano_nacimiento, insta, espacio, posicion_inicial = [0,0], velocidad=1):
        self.nombre = nombre
        self.ano_nacimiento = ano_nacimiento
        self.insta = insta
        self.posicion = posicion_inicial [:]
        self.velocidad = velocidad
        self.edad = 2026 - self.ano_nacimiento
        self.espacio = None

        if espacio is None:
            raise ValueError("Persona debe crearse dentro del espacio.")

        
        espacio.agregar_persona(self)


    def saludar(self):
        saludo = f"Hola, me llamo {self.nombre} y tengo {self.edad} anos."
        print(saludo)

    def pedir_insta(self):
        mensaje = f"{self.nombre}:Vaya me caes muy bien, pasame tu insta para quedar un dia de estos, sigueme en: {self.insta}."
        print(mensaje)

    def dar_insta(self):
        mensaje = f"{self.nombre}: Justamanete, pense lo mismo, el mio es: {self.insta}."
        print(mensaje)

    def discutir(self):
        mensaje = f"{self.nombre}: OYE CUAL ES TU PROBLEMA?!"
        print(mensaje)
    
    def mirar_mal(self):
        mensaje = f"{self.nombre}: (mira mal a la otra persona), 'Fue un accidente tampoco es para tanto'"
        print(mensaje)

    def mover(self):
        dx = random.randint(-1*self.velocidad,self.velocidad)
        dy = random.randint(-1*self.velocidad,self.velocidad)
        self.posicion = [self.posicion[0] + dx, self.posicion[1] + dy]

        if self.espacio is not None:
            self.posicion[0] = max(0, min(self.posicion[0], self.espacio.size_x - 1))
            self.posicion[1] = max(0, min(self.posicion[1], self.espacio.size_y - 1))

    def mover_a(self, x, y):
        if self.espacio == None:
            return
        
        if 0 <= x < self.espacio.size_x and 0<= y < self.espacio.size_y:
            self.posicion = [x,y]

    def hablar(self, con_quien, mensaje):
        if self.espacio != con_quien.espacio:
            return
        print(f"{self.nombre}: {mensaje}")
   
    def mover_hacia(self, otra_persona):
        if self.espacio != otra_persona.espacio:
            return
        self.posicion = otra_persona.posicion[:]
  
    def salir_del_espacio(self):
        from Modulo_utils import ESPACIO_FUERA

        if self.espacio is None:
            return
        self.espacio.eliminar_persona(self)
        ESPACIO_FUERA.agregar_persona(self)
        self.posicion = [0, 0]


    def donde(self):
        return f"{self.nombre} esta en {self.posicion} en la {self.espacio.nombre}"
        

class Espacio:
    def __init__(self, nombre, tamano = (0,0)):
        self.nombre = nombre
        self.size_x = tamano [0]
        self.size_y = tamano [1]
        self.personas = []

    def agregar_persona(self, persona):
        if persona not in self.personas:
            self.personas.append(persona)

        persona.espacio = self

        persona.posicion[0] = max(0, min(persona.posicion[0], self.size_x - 1))
        persona.posicion[1] = max(0, min(persona.posicion[1], self.size_y -1))

    def eliminar_persona(self, persona):
        if persona in self.personas:
            self.personas.remove(persona)

    def mover_persona(self, persona, x, y):
        if persona not in self.personas:
            return
        
        if 0<= x < self.size_x and 0 <= y < self.size_y:
            persona.posicion = [x, y]

    def buscar_persona_por_nombre(self, nombre):
        for p in self.personas:
            if p.nombre == nombre:
                return p 
        return None


    def listar_personas(self):
        for p in self.personas:
            print(p.nombre)

        