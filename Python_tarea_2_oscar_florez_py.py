"""Módulo de control de temperatura para autoclave (Tarea 2)."""

temperatura = 110.0
sistema_activo = True
iteraciones = 0
MAX_ITERACIONES = 20

while sistema_activo and iteraciones < MAX_ITERACIONES:
    iteraciones += 1
    if temperatura > 130:
        print(f"Iteración {iteraciones}: ALERTA CRÍTICA ({temperatura}°C) - Parada de emergencia")
        sistema_activo = False
    elif temperatura < 115:
        print(f"Iteración {iteraciones}: Calentando autoclave ({temperatura}°C)")
        temperatura += 2.0
    elif 115 <= temperatura <= 121:
        print(f"Iteración {iteraciones}: Fase estable de esterilización ({temperatura}°C)")
        temperatura += 1.0
    else:
        print(f"Iteración {iteraciones}: Enfriamiento activo ({temperatura}°C)")
        temperatura -= 3.0

