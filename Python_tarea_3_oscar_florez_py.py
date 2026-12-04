# =====================================================================
# SCRIPT CORREGIDO: DICCIONARIO ANIDADO CON CONSULTA SEGURA CONTROLADA
# =====================================================================

# 1. MACROESTRUCTURA DE DATOS LIMPIA Y CORRECTAMENTE ANIDADA
power_sdm = {
    "0x00": {
        "phase": "L1", 
        "data_format": "Float32", 
        "alarm_threshold": 250.0
    },
    "0x06": {
        "phase": "L1", 
        "data_format": "Float32", 
        "alarm_threshold": 100.0
    },
    "0x46": {
        "phase": "System", 
        "data_format": "Float32", 
        "alarm_threshold": 52.0
    }
}

# 2. LOGICA DE CONSULTA SEGURA CON MÉTODO .GET() Y CONTROL DE INTENTOS
intentos = 0
max_intentos = 3

print("--- SISTEMA DE CONTROL DE REGISTROS ELÉCTRICOS SDM630 ---")

while intentos < max_intentos:
    direccion = input("\nIngrese dirección hexadecimal a consultar (0x00, 0x06, 0x46): ").strip()
    
    # Consulta segura en el diccionario para evitar caídas del intérprete
    registro = power_sdm.get(direccion)
    
    if registro:
        print(f"\n[ÉXITO] Parámetros en la dirección {direccion}:")
        for parametro, valor in registro.items():
            print(f"  -> {parametro}: {valor}")
        break  # Finalización exitosa del ciclo tras encontrar el dato
    else:
        intentos += 1
        print(f"[ALERTA] Registro inválido. Intentos restantes: {max_intentos - intentos}")

if intentos == max_intentos:
    print("\n[BLOQUEO DE TERMINAL] Demasiados intentos fallidos. Búsqueda abortada por seguridad de memoria.")
