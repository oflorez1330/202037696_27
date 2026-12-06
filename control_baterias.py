
# ==========================================================
# TRABAJO 2 - RECONSTRUCCION Y CORRECCION DE CODIGO
# Proyecto: Gestion de Voltaje en Banco de Baterias
# de Nodo UNAD
# Sensor: INA219
# Estado: CODIGO CORREGIDO Y REFACTORIZADO
# Autor: Denner Manuel Villamizar Jerez
# ==========================================================

voltios = 24.0
chequeo_baterias = True

while chequeo_baterias:

    if voltios > 30:
        print("PELIGRO: Sobretension extrema. Fusible abierto.")
        chequeo_baterias = False

    elif voltios < 21:
        print("Proteccion: Desconexion de carga por descarga")
        voltios += 1.0

    elif voltios >= 21 and voltios <= 27.5:
        print("Proteccion: Sistema operativo en flotacion")
        voltios += 0.2

    else:
        print("Proteccion: Disipador termico activado")
        voltios -= 1.5
