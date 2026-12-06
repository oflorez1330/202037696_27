# ESCENARIO 5: Diccionario corregido y estructurado jerárquicamente
Código corregido monoespaciado 
caudal = 10.0  # Lectura inicial de prueba (L/min)

for ciclo in range(50):
    if caudal > 25:
        print("VALIDACIÓN: Lote descartado por turbulencia")
        break
    elif caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5
    elif 12 <= caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1
    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0
