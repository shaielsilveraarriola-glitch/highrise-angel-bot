# --- BOT ANGELICAL PARA HIGHRISE ---
# Bienvenida + música simulada (DJ)
# Estilo informal y cute 👼✨

import time

# 👉 CAMBIÁ ESTO
NOMBRE_SALA = "grabs 100%💜💛 rare10g"
ADMINS = ["@shaielowo"]

playlist = [
    "🎶 👼 Angel Baby – Troye Sivan",
    "🎵 🤍 Young And Beautiful – Lana Del Rey",
    "🎧 ☁️ Moon Song – Phoebe Bridgers",
    "🎶 ✨ Heaven – Cigarettes After Sex"
]

cancion_actual = 0

def bienvenida(usuario):
    print(f"✨👼 Bienvenid@ {usuario} 🤍 que la pases bonito ✨")

def mostrar_cancion():
    print(f"📻 Ahora suena: {playlist[cancion_actual]}")

print("👼 Bot angelical ENCENDIDO")
print("💭 (Simulación local por ahora)")

# Simulación básica (esto es solo para probar)
while True:
    comando = input(">> ")

    if comando == "!song":
        mostrar_cancion()

    elif comando == "!next":
        cancion_actual = (cancion_actual + 1) % len(playlist)
        print("✨🎶 Cambiando música suavemente…")
        mostrar_cancion()

    elif comando.startswith("join "):
        user = comando.replace("join ", "")
        bienvenida(user)