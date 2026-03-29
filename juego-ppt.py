nombre1 = input("como se llamara el jugador 1?")
nombre2 = input("como se llamara el jugador 2?")


jugador1 = input("hola jugador1, que elijes? piedra, papel o tijera?: ")
jugador2 = input("hola jugador2, que elijes? piedra, papel o tijera?: ")


condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
condicion2 = jugador1 == "papel" and jugador2 == "tijera"
condicion3 = jugador1 == "tijera" and jugador2 == "tijera"

if jugador1 == jugador2:
     print("ha sido un empate")
elif condicion1 or condicion2 or condicion3:
     print("ha ganado: ", nombre1)
else:
     print("ha ganado", nombre2)


