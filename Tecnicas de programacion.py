#Desarrollo de Ejemplos de Técnicas de Programación 

# En este código se implementan las técnicas de programación: Abstracción, Encapsulamiento, Herencia y Polimorfismo 
 
class Persona:
    def __init__(self, nombre, apellido, genero, edad):
    
        self.nombre = nombre
        self.apellido = apellido
        self.genero = genero
        self.edad = edad


# Abstraccion 
# Método para mostrar información de la persona
    def mostrar_informacion(self):
        return f"{self.nombre} {self.apellido}, ({self.genero}), {self.edad} años"


# Encapsulamiento
# Métodos para actualizar atributos de la clase Persona
    def actualizar_edad(persona, nueva_edad):
        if nueva_edad >= 0:
            persona.edad = nueva_edad
        else:
            raise ValueError("La edad no puede ser negativa")
    def actualizar_genero(persona, nuevo_genero):
        persona.genero = nuevo_genero
    
    def actualizar_nombre(persona, nuevo_nombre):
        persona.nombre = nuevo_nombre


# Herencia 
# La clase Empleado hereda de la clase Persona
class Empleado(Persona):
    def __init__(self, nombre, apellido, genero, edad, puesto, salario):
        super().__init__(nombre, apellido, genero, edad)
        self.puesto = puesto
        self.salario = salario


# Polimorfismo
# Una función que maneja diferentes tipos de objetos que heredan de Persona
def mostrar_informacion_empleado(empleado):
    return f"{empleado.nombre} {empleado.apellido}, ({empleado.genero}), {empleado.edad} años, Puesto: {empleado.puesto}, Salario: ${empleado.salario}"


# Ejemplo practico de uso de las técnicas de programación
persona1 = Persona("Ana", "Gomez", "Femenino", 28)
print(persona1.mostrar_informacion())

empleado1 = Empleado("Luis", "Martinez", "Masculino", 35, "Ingeniero", 75000)
print(mostrar_informacion_empleado(empleado1))



print ("-----Datos Actualizados-----")
# Actualizar edad usando encapsulamiento

# En esta parte se muestran las actualizaciones de los datos utilizando los métodos de encapsulamiento
Persona.actualizar_edad(persona1, 29)
print(persona1.mostrar_informacion())
Persona.actualizar_genero(empleado1, "femenino")
Persona.actualizar_nombre(empleado1, "Luisa")
print(mostrar_informacion_empleado(empleado1))