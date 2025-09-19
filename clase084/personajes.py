class personajes:
    def __init__(self, Nombre, Genero, Arma, Rol, Habilidades):
        self.Nombre = Nombre
        self.Genero = Genero
        self.Arma = Arma
        self.Rol = Rol
        self.Habilidades = Habilidades

    def __str__(self):
        return f"Nombre: {self.Nombre}, Género: {self.Genero}, Arma: {self.Arma}, Rol: {self.Rol}, Habilidades: {self.Habilidades}"
    
    def saludar(self):
         return f"Hola {self.Nombre}, ¿cómo estás?"

personaje1 = personajes('Ivor', 'Masculino','Hacha', 'Capitan', 'Daño')
personaje2 = personajes('Cecia', 'Femenino','Hacha', 'Infanteria', 'Ataques Basicos')
personaje3 = personajes('Artur', 'Masculino','Arco', 'Arqueros', 'Daño')
personaje4 = personajes('Rosky', 'Masculino','Lanza', 'Piqueros', 'Daño')
personaje5 = personajes('Helgar', 'Femenino','Lanza', 'Piqueros', 'Coontrataque')


        
print(personaje1.Rol)
print(personaje2.Genero)
print(personaje3.Arma)
print(personaje4.Nombre)
print(personaje5.Habilidades)

print("_"*100)

print(personaje1)
print(personaje2)
print(personaje3)
print(personaje4)
print(personaje5)

print("_"*100)

print(personaje1.saludar())
print(personaje2.saludar())
print(personaje3.saludar())
print(personaje4.saludar())
print(personaje5.saludar())

print("_"*100)