# ESCENARIO 5: Diccionario corregido y estructurado jerárquicamente
mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}


MAX_INTENTOS = 3
intentos = 0

print("=== SISTEMA DE CONSULTA DE REGISTROS MPPT PHOCOS ===")

while intentos < MAX_INTENTOS:
    # Solicitar dirección al usuario por teclado
    direccion = input(f"\n[Intento {intentos + 1}/{MAX_INTENTOS}] Ingrese la dirección del registro (ej. 0x10, 0x11, 0x15): ").strip()
    
    # Búsqueda segura mediante el método .get()
    registro = mppt_phocos.get(direccion)
    
    if registro is not None:
        print(f"\n[ÉXITO] Registro '{direccion}' encontrado:")
        print(f"  - hardware_source : {registro.get('hardware_source')}")
        print(f"  - max_safe_value     : {registro.get('max_safe_value')}")
        print(f"  - system_flag    : {registro.get('system_flag')}")
        break  # Finaliza el ciclo al encontrar el registro con éxito
    else:
        intentos += 1
        print(f'[ERROR] La dirección "{direccion}" no existe en el mapa de memoria.')
        if intentos < MAX_INTENTOS:
            print(f"Le quedan {MAX_INTENTOS - intentos} intento(s).")
        else:
            print("\n[ALERTA] Ha superado el límite de intentos permitidos. Consulta finalizada.")
