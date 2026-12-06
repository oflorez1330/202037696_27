# ==========================================================
# ACTIVIDAD 3 - ESCENARIO 2
# Giroscopio e Inclinometro de Maquinaria Pesada
# Sensor: MPU6050
# Programa: Consulta Segura de Registros MPU6050
# Estado: CODIGO MEJORADO Y FUNCIONAL
# ==========================================================

registro_mpu = {

    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },

    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },

    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100
    }

}

max_intentos = 3
intentos = 0

while intentos < max_intentos:

    consulta = input(
        "\nIngrese la direccion hexadecimal o el nombre del registro: "
    ).strip()

    datos = None

    # Buscar por direccion hexadecimal
    for direccion, registro in registro_mpu.items():
        if consulta.lower() == direccion.lower():
            datos = registro
            break

    # Buscar por nombre del registro
    if datos is None:
        for registro in registro_mpu.values():
            if consulta.upper() == registro.get(
                "register_name", ""
            ).upper():
                datos = registro
                break

    # Mostrar resultado de la consulta
    if datos is not None:
        print("\n--- REGISTRO ENCONTRADO ---")
        print(f"Nombre: {datos.get('register_name', 'No disponible')}")
        print(f"Máscara de bits: {datos.get('bit_mask', 0):#04x}")
        print(
            f"Frecuencia de muestreo: "
            f"{datos.get('sampling_rate', 'No disponible')} Hz"
        )
        break

    else:
        intentos += 1
        print(
            f"Registro no encontrado. "
            f"Intento {intentos} de {max_intentos}."
        )

if intentos == max_intentos:
    print("\nSe alcanzó el límite de intentos. Programa finalizado.")
