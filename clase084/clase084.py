class persona:

    def __init__(self, Nombre, Apellido, Edad):
        self.Nombre = Nombre
        self.Apellido = Apellido
        self.Edad = Edad

persona1 = persona('Nicolas','Cristiano', 17)
persona2 = persona('Sebastian','Cristiano', 17)
persona3 = persona('Mateo','Bazuco', 16)
persona4 = persona('Camilo','Sanchez', 18)
persona5 = persona('Jaun','Daza', 18)


persona1.Nombre = "Jesus"
persona2.Apellido = "Torres"

print(persona1.Nombre)
print(persona2.Apellido)
print(persona3.Edad)
print(persona4.Nombre)
print(persona5.Edad)