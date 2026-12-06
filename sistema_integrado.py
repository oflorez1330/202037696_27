"""Sistema Integrado de Control Industrial y Consulta de Registros (Grupo 27).

Integra los módulos de control de proceso (Tarea 2) y consulta segura
de diccionarios de hardware (Tarea 3) bajo el estándar PEP 8.
"""

# =====================================================================
# 1. DICCIONARIOS DE DATOS DE HARDWARE (TAREA 3)
# =====================================================================

POWER_SDM = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0,
    },
}

MPPT_PHOCOS = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


# =====================================================================
# 2. MÓDULOS DE CONTROL DE PROCESOS INDUSTRIALES (TAREA 2)
# =====================================================================

def controlar_autoclave():
    """Controla el ciclo térmico de esterilización en el autoclave."""
    print("\n--- MÓDULO 1: CONTROL DE TEMPERATURA AUTOCLAVE ---")
    temperatura = 110.0
    sistema_activo = True
    iteraciones = 0
    max_iteraciones = 20

    while sistema_activo and iteraciones < max_iteraciones:
        iteraciones += 1
        if temperatura > 130:
            print(
                f"Iteración {iteraciones}: [ALERTA] Temperatura crítica "
                f"({temperatura}°C) - Parada de emergencia"
            )
            sistema_activo = False
        elif temperatura < 115:
            print(
                f"Iteración {iteraciones}: [INFO] Calentando autoclave "
                f"({temperatura}°C)"
            )
            temperatura += 2.0
        elif 115 <= temperatura <= 121:
            print(
                f"Iteración {iteraciones}: [ÉXITO] Fase estable de "
                f"esterilización ({temperatura}°C)"
            )
            temperatura += 1.0
        else:
            print(
                f"Iteración {iteraciones}: [INFO] Enfriamiento activo "
                f"({temperatura}°C)"
            )
            temperatura -= 3.0


def controlar_caudal_destilacion():
    """Regula el flujo de caudal en la etapa de destilación."""
    print("\n--- MÓDULO 2: CONTROL DE CAUDAL DE DESTILACIÓN ---")
    caudal = 10.0

    for _ in range(50):
        if caudal > 25:
            print("[ALERTA] VALIDACIÓN: Lote descartado por turbulencia")
            break
        elif caudal < 12:
            print("[INFO] Ajuste: Abriendo electroválvula de entrada")
            caudal += 1.5
        elif 12 <= caudal <= 18:
            print("[ÉXITO] Ajuste: Caudal de destilación en zona óptima")
            caudal += 0.1
        else:
            print("[INFO] Ajuste: Cerrando compuerta por exceso de flujo")
            caudal -= 2.0


def controlar_banco_baterias():
    """Gestiona la estabilidad de voltaje en el banco de baterías INA219."""
    print("\n--- MÓDULO 3: GESTIÓN DE VOLTAJE BATERÍAS (INA219) ---")
    voltios = 24.0
    chequeo_baterias = True
    iteraciones = 0
    max_iteraciones = 20

    while chequeo_baterias and iteraciones < max_iteraciones:
        iteraciones += 1
        if voltios > 30:
            print("[ALERTA] PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < 21:
            print("[INFO] Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif 21 <= voltios <= 27.5:
            print("[ÉXITO] Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("[INFO] Protección: Disipador térmico activado")
            voltios -= 1.5


# =====================================================================
# 3. MÓDULOS DE CONSULTA SEGURA DE REGISTROS (TAREA 3)
# =====================================================================

def consultar_sdm630():
    """Consulta de forma segura registros eléctricos del medidor SDM630."""
    print("\n--- CONSULTA DE REGISTROS ELÉCTRICOS SDM630 ---")
    intentos = 0
    max_intentos = 3

    while intentos < max_intentos:
        direccion = input(
            "\nIngrese dirección hexadecimal (0x00, 0x06, 0x46): "
        ).strip().lower()
        registro = POWER_SDM.get(direccion)

        if registro:
            print(f"\n[ÉXITO] Parámetros en la dirección {direccion}:")
            for parametro, valor in registro.items():
                print(f"  -> {parametro}: {valor}")
            return
        intentos += 1
        print(
            f"[ALERTA] Registro inválido. "
            f"Intentos restantes: {max_intentos - intentos}"
        )

    print("\n[ERROR] Demasiados intentos fallidos. Búsqueda abortada.")


def consultar_mppt_phocos():
    """Consulta registros del controlador solar MPPT Phocos."""
    print("\n--- CONSULTA DE REGISTROS MPPT PHOCOS ---")
    max_intentos = 3
    intentos = 0

    while intentos < max_intentos:
        direccion = input(
            f"\n[Intento {intentos + 1}/{max_intentos}] "
            "Ingrese dirección (0x10, 0x11, 0x15): "
        ).strip().lower()
        registro = MPPT_PHOCOS.get(direccion)

        if registro is not None:
            print(f"\n[ÉXITO] Registro '{direccion}' encontrado:")
            print(f"  - hardware_source: {registro.get('hardware_source')}")
            print(f"  - max_safe_value: {registro.get('max_safe_value')}")
            print(f"  - system_flag: {registro.get('system_flag')}")
            return
        intentos += 1
        print(
            f"[ALERTA] La dirección '{direccion}' no existe. "
            f"Intentos restantes: {max_intentos - intentos}"
        )

    print("\n[ERROR] Límite de intentos superado. Consulta finalizada.")


def consultar_mpu6050():
    """Consulta registros del giroscopio e inclinómetro MPU6050."""
    print("\n--- CONSULTA DE REGISTROS SENSOR MPU6050 ---")
    max_intentos = 3
    intentos = 0

    while intentos < max_intentos:
        consulta = input(
            "\nIngrese dirección hexadecimal o nombre del registro: "
        ).strip()
        datos = None

        for direccion, registro in REGISTRO_MPU.items():
            if consulta.lower() == direccion.lower():
                datos = registro
                break

        if datos is None:
            for registro in REGISTRO_MPU.values():
                nombre = registro.get("register_name", "").upper()
                if consulta.upper() == nombre:
                    datos = registro
                    break

        if datos is not None:
            print("\n[ÉXITO] Registro encontrado:")
            print(f"  - Nombre: {datos.get('register_name', 'No disponible')}")
            print(f"  - Máscara de bits: {datos.get('bit_mask', 0):#04x}")
            print(
                f"  - Frecuencia de muestreo: "
                f"{datos.get('sampling_rate', 'No disponible')} Hz"
            )
            return

        intentos += 1
        print(
            f"[ALERTA] Registro no encontrado. "
            f"Intento {intentos} de {max_intentos}."
        )

    print("\n[ERROR] Se alcanzó el límite de intentos. Consulta finalizada.")


# =====================================================================
# 4. MENÚ PRINCIPAL DE EJECUCIÓN INTEGRADA
# =====================================================================

def ejecutar_sistema():
    """Ejecuta el menú principal del sistema industrial integrado."""
    opciones = {
        "1": controlar_autoclave,
        "2": controlar_caudal_destilacion,
        "3": controlar_banco_baterias,
        "4": consultar_sdm630,
        "5": consultar_mppt_phocos,
        "6": consultar_mpu6050,
    }

    while True:
        print("\n=================================================")
        print(" SISTEMA INTEGRADO DE AUTOMATIZACIÓN INDUSTRIAL")
        print("=================================================")
        print("1. Control de temperatura (Autoclave)")
        print("2. Control de caudal (Destilación)")
        print("3. Gestión de voltaje (Banco de baterías INA219)")
        print("4. Consulta registros eléctricos (SDM630)")
        print("5. Consulta registros solares (MPPT Phocos)")
        print("6. Consulta registros inerciales (MPU6050)")
        print("0. Salir")

        seleccion = input("\nSeleccione el módulo a ejecutar: ").strip()
        if seleccion == "0":
            print("[INFO] Cerrando sistema integrado...")
            break
        accion = opciones.get(seleccion)
        if accion:
            accion()
        else:
            print("[ERROR] Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_sistema()

