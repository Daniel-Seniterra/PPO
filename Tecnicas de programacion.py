#Desarrollo de Ejemplos de Técnicas de Programación 
 
class Persona:
    def __init__(self, nombre, apellido, genero, edad):
    
        self.nombre = nombre
        self.apellido = apellido
        self.genero = genero
        self.edad = edad


#Abstraccion
    def mostrar_informacion(self):
        return f"{self.nombre} {self.apellido}, ({self.genero}), {self.edad} años"


#Encapsulamiento
    def actualizar_edad(persona, nueva_edad):
        if nueva_edad >= 0:
            persona.edad = nueva_edad
        else:
            raise ValueError("La edad no puede ser negativa")
    def actualizar_genero(persona, nuevo_genero):
        persona.genero = nuevo_genero
    
    def actualizar_nombre(persona, nuevo_nombre):
        persona.nombre = nuevo_nombre


#Herencia
class Empleado(Persona):
    def __init__(self, nombre, apellido, genero, edad, puesto, salario):
        super().__init__(nombre, apellido, genero, edad)
        self.puesto = puesto
        self.salario = salario


#Polimorfismo
def mostrar_informacion_empleado(empleado):
    return f"{empleado.nombre} {empleado.apellido}, ({empleado.genero}), {empleado.edad} años, Puesto: {empleado.puesto}, Salario: ${empleado.salario}"


#Ejemplo de uso
persona1 = Persona("Ana", "Gomez", "Femenino", 28)
print(persona1.mostrar_informacion())

empleado1 = Empleado("Luis", "Martinez", "Masculino", 35, "Ingeniero", 75000)
print(mostrar_informacion_empleado(empleado1))



print ("-----Datos Actualizados-----")
# Actualizar edad usando encapsulamiento
Persona.actualizar_edad(persona1, 29)
print(persona1.mostrar_informacion())
Persona.actualizar_genero(empleado1, "femenino")
Persona.actualizar_nombre(empleado1, "Luisa")
print(mostrar_informacion_empleado(empleado1))