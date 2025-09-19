import random

class Personaje:
    def __init__(self, nombre, vida=100, ataque=20, defensa=10):
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque
        self.defensa = defensa

    def __str__(self):
        return f"{self.nombre} (Vida: {self.vida}, Ataque: {self.ataque}, Defensa: {self.defensa})"

    def atacar(self, enemigo):
        daño = max(0, self.ataque - enemigo.defensa + random.randint(-5, 5))
        enemigo.vida -= daño
        return f"{self.nombre} ataca a {enemigo.nombre} y causa {daño} de daño"

    def defender(self):
        defensa_extra = random.randint(5, 15)
        self.defensa += defensa_extra
        return f"{self.nombre} se defiende y aumenta su defensa en +{defensa_extra}"

# Crear tu personaje
nombre_jugador = input("Elige el nombre de tu personaje: ")
jugador = Personaje(nombre_jugador)

# Crear enemigos automáticamente
enemigos = [Personaje(f"Enemigo{i+1}", vida=50, ataque=15, defensa=5) for i in range(5)]

print("\n¡Comienza el juego!")
print(f"Tu personaje: {jugador}")
print("Enemigos:")
for e in enemigos:
    print(e)

# Bucle del juego
while jugador.vida > 0 and any(e.vida > 0 for e in enemigos):
    print("\nElige tu acción:")
    print("1. Atacar")
    print("2. Defender")
    opcion = input("> ")

    if opcion == "1":
        # elegir enemigo vivo
        vivos = [e for e in enemigos if e.vida > 0]
        for i, e in enumerate(vivos):
            print(f"{i+1}. {e}")
        eleccion = int(input("¿A qué enemigo atacas?: ")) - 1
        objetivo = vivos[eleccion]
        print(jugador.atacar(objetivo))

    elif opcion == "2":
        print(jugador.defender())

    # turno de enemigos
    for enemigo in enemigos:
        if enemigo.vida > 0:
            accion = random.choice(["atacar", "esperar"])
            if accion == "atacar":
                print(enemigo.atacar(jugador))
            else:
                print(f"{enemigo.nombre} está observando...")

    # estado actual
    print("\nEstado actual:")
    print(jugador)
    for e in enemigos:
        print(e)

# Resultado final
if jugador.vida > 0:
    print("\n🎉 ¡Has ganado!")
else:
    print("\n💀 Has sido derrotado...")
