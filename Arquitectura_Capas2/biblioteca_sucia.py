import json
from datetime import datetime

# ==============================================================================
# --- VARIABLES GLOBALES (Líneas 5-7: Violación de Encapsulamiento) ---
# ==============================================================================
BD_LIBROS = []
BD_PRESTAMOS = {}
MULTAS_COBRADAS = 0.0

def iniciar_biblioteca():
    global BD_LIBROS, BD_PRESTAMOS, MULTAS_COBRADAS
    print("--- INICIANDO BIBLIOTECA SUCIA (MODO ACOPLADO) ---")
    # (Líneas 13-19: Datos crudos hardcoded en diccionarios sin tipado ni entidades)
    BD_LIBROS = [
        {"isbn": "978-1", "titulo": "Clean Code", "copias": 1, "tipo": "Reserva"},
        {"isbn": "978-2", "titulo": "Python Avanzado", "copias": 3, "tipo": "Regular"}
    ]
    BD_PRESTAMOS = {
        "user123": [{"isbn": "978-2", "fecha": "2026-05-01", "devuelto": False}]
    }
    MULTAS_COBRADAS = 25.0

# ==============================================================================
# --- FUNCIÓN GIGANTE TODO EN UNO (Violación de SRP y KISS) ---
# ==============================================================================
def procesar_prestamo_devolucion_y_multa_todo_en_uno(id_usuario, isbn, operacion, dias_retraso=0):
    global BD_LIBROS, BD_PRESTAMOS, MULTAS_COBRADAS
    print(f"\n[LOG GLOBAL] Procesando {operacion} para usuario {id_usuario} en libro {isbn}")
    
    # 1. VALIDACIÓN IN SITU (Líneas 27-34: Acoplamiento fuerte con la estructura interna)
    libro_encontrado = None
    for lib in BD_LIBROS:
        if lib["isbn"] == isbn:
            libro_encontrado = lib
            break
            
    if not libro_encontrado:
        print("ERROR: El libro no existe.")
        return False

    # 2. LÓGICA DE NEGOCIO MEZCLADA DIRECTAMENTE CON ACTUALIZACIÓN DE ESTADOS
    if operacion == "PRESTAMO":
        if libro_encontrado["copias"] <= 0:
            print("ERROR: No hay copias disponibles.")
            return False
            
        if libro_encontrado["tipo"] == "Reserva":
            print("ALERTA: Libro de reserva critica. Requiere autorizacion especial.")
        
        # Modificación directa de la variable global externa
        libro_encontrado["copias"] -= 1
        if id_usuario not in BD_PRESTAMOS:
            BD_PRESTAMOS[id_usuario] = []
        BD_PRESTAMOS[id_usuario].append({"isbn": isbn, "fecha": "2026-05-20", "devuelto": False})
        print(f"Préstamo exitoso de: {libro_encontrado['titulo']}")

    elif operacion == "DEVOLUCION":
        # 3. DUPLICACIÓN DE LÓGICA IMPERATIVA (Líneas 52-57: Violación de DRY)
        prestamo_activo = None
        if id_usuario in BD_PRESTAMOS:
            for prestamo in BD_PRESTAMOS[id_usuario]:
                if prestamo["isbn"] == isbn and not prestamo["devuelto"]:
                    prestamo_activo = prestamo
                    break
        
        if not prestamo_activo:
            print("ERROR: No se encontro un prestamo activo para este libro.")
            return False

        # Modificación de estados en caliente
        prestamo_activo["devuelto"] = True
        libro_encontrado["copias"] += 1

        # 4. MEZCLA DE DOMINIOS (Líneas 67-72: Lógica financiera metida en biblioteca)
        if dias_retraso > 0:
            monto_multa = dias_retraso * 2.50
            if libro_encontrado["tipo"] == "Reserva":
                monto_multa *= 2  # Regla de negocio oculta/penalización doble
            MULTAS_COBRADAS += monto_multa
            print(f"MULTA GENERADA: Usuario debe ${monto_multa} por retraso.")

    # 5. PERSISTENCIA DIRECTA (Líneas 75-80: Acoplamiento rígido con el sistema de archivos)
    try:
        with open("dump_biblioteca.json", "w") as f:
            json.dump({
                "libros": BD_LIBROS, 
                "prestamos": BD_PRESTAMOS, 
                "multas": MULTAS_COBRADAS
            }, f, indent=4)
        print("PERSISTENCIA: Datos volcados a dump_biblioteca.json exitosamente.")
    except Exception as ex:
        print(f"Error catastrófico guardando archivo: {ex}")

    # 6. NOTIFICACIÓN INTEGRADA (Líneas 83-84: Acoplamiento con infraestructura de red/comunicación)
    print(f"ENVIANDO SMS DIRECTO AL USUARIO {id_usuario} -> Su transaccion {operacion} fue procesada.")
    return True

# ==============================================================================
# --- OTRA FUNCIÓN DUPLICADA PARA REPORTES (Líneas 90-97: Violación de DRY) ---
# ==============================================================================
def generar_reporte_biblioteca():
    global BD_LIBROS, BD_PRESTAMOS, MULTAS_COBRADAS
    print("\n==============================================")
    print("REPORTES DE PRESTAMOS ACTIVOS (METODO SUCIO)")
    print("==============================================")
    for usuario, lista in BD_PRESTAMOS.items():
        for p in lista:
            if not p["devuelto"]:
                # Bucle anidado ineficiente repetido por falta de objetos del dominio
                tit = "Desconocido"
                for l in BD_LIBROS:
                    if l["isbn"] == p["isbn"]:
                        tit = l["titulo"]
                print(f"Usuario: {usuario} tiene prestado '{tit}' [ISBN: {p['isbn']}]")
    print(f"Caja Historica de Multas Totales: ${MULTAS_COBRADAS}")
    print("==============================================\n")

# ==============================================================================
# --- FLUJO DE EJECUCIÓN DIRECTO (Scripting puro sin control de arquitectura) ---
# ==============================================================================
if __name__ == "__main__":
    iniciar_biblioteca()
    
    # Intento 1: Prestar libro "Clean Code" (Es tipo Reserva, genera Alerta)
    procesar_prestamo_devolucion_y_multa_todo_en_uno(
        id_usuario="user456", 
        isbn="978-1", 
        operacion="PRESTAMO"
    )
    
    # Intento 2: Devolución con retraso de 4 días de "Python Avanzado"
    # Al ser tipo "Regular", calcula: 4 días * $2.50 = $10.00 de multa.
    procesar_prestamo_devolucion_y_multa_todo_en_uno(
        id_usuario="user123", 
        isbn="978-2", 
        operacion="DEVOLUCION", 
        dias_retraso=4
    )
    
    # Imprimir el reporte final basado en las variables globales mutadas
    generar_reporte_biblioteca()