planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15]
}

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe ingresar un número entero")

def cupos(tipo):
    total = 0
    tipo_lower = tipo.lower()
    for codigo, info in planes.items():
        if info[1].lower() == tipo_lower:
            if codigo in inscripciones:
                total += inscripciones[codigo][1]
    print(f"El total de cupos disponibles es: {total}")

def busqueda_precio(p_min, p_max):
    resultados = []
    for codigo, info in inscripciones.items():
        precio = info[0]
        cupos_disp = info[1]
        if p_min <= precio <= p_max and cupos_disp > 0:
            nombre = planes.get(codigo, [''])[0]
            resultados.append(f"{nombre}--{codigo}")
    if not resultados:
        print("No hay planes en ese rango de precios.")
    else:
        resultados.sort()
        print("Los planes encontrados son:", resultados)

def buscar_codigo(codigo):
    codigo_upper = codigo.upper()
    return any(k.upper() == codigo_upper for k in inscripciones)

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        codigo_upper = codigo.upper()
        actual_codigo = next(k for k in inscripciones if k.upper() == codigo_upper)
        inscripciones[actual_codigo][0] = nuevo_precio
        return True
    return False

# Funciones de validación
def validar_codigo(codigo):
    if not codigo or codigo.strip() == "":
        return False
    codigo_upper = codigo.upper()
    return not any(k.upper() == codigo_upper for k in planes)

def validar_nombre(nombre):
    return bool(nombre and nombre.strip())

def validar_tipo(tipo):
    return tipo.lower() in {'mensual', 'trimestral', 'anual'}

def validar_duracion(duracion):
    try:
        d = int(duracion)
        return d > 0
    except ValueError:
        return False

def validar_acceso_piscina(respuesta):
    return respuesta.lower() in ['s', 'n']

def validar_incluye_clases(respuesta):
    return respuesta.lower() in ['s', 'n']

def validar_horario(horario):
    return bool(horario and horario.strip())

def validar_precio(precio):
    try:
        p = int(precio)
        return p > 0
    except ValueError:
        return False

def validar_cupos(cupos_val):
    try:
        c = int(cupos_val)
        return c >= 0
    except ValueError:
        return False

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos_val):
    if not validar_codigo(codigo):
        return False
    planes[codigo] = [nombre, tipo.lower(), int(duracion), acceso_piscina, incluye_clases, horario]
    inscripciones[codigo] = [int(precio), int(cupos_val)]
    return True

def eliminar_plan(codigo):
    if buscar_codigo(codigo):
        codigo_upper = codigo.upper()
        actual_codigo = next(k for k in planes if k.upper() == codigo_upper)
        del planes[actual_codigo]
        del inscripciones[actual_codigo]
        return True
    return False

# --- Ejecución directa del programa ---
while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("====================================")
    
    opcion = leer_opcion()
    
    if opcion == 1:
        tipo = input("Ingrese tipo de plan a consultar: ")
        cupos(tipo)
    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min >= 0 and p_max >= p_min:
                    busqueda_precio(p_min, p_max)
                    break
                else:
                    print("Valores inválidos (mínimo >= 0 y mínimo <= máximo)")
            except ValueError:
                print("Debe ingresar valores enteros")
    elif opcion == 3:
        while True:
            codigo = input("Ingrese código del plan: ")
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
                if nuevo_precio > 0:
                    if actualizar_precio(codigo, nuevo_precio):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                    if input("¿Desea actualizar otro precio (s/n)? ").lower() != 's':
                        break
                else:
                    print("El precio debe ser mayor que cero")
            except ValueError:
                print("Debe ingresar un número entero para el precio")
    elif opcion == 4:
        print("Ingrese los datos del nuevo plan:")
        codigo = input("Ingrese código del plan: ")
        nombre = input("Ingrese nombre del plan: ")
        tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
        duracion = input("Ingrese duración (meses): ")
        acceso = input("¿Incluye acceso a piscina? (s/n): ")
        clases = input("¿Incluye clases grupales? (s/n): ")
        horario = input("Ingrese horario: ")
        precio = input("Ingrese precio: ")
        cupos_val = input("Ingrese cupos: ")
        
        if not validar_codigo(codigo):
            print("Código inválido o ya existe")
            continue
        if not validar_nombre(nombre):
            print("Nombre inválido")
            continue
        if not validar_tipo(tipo):
            print("Tipo inválido")
            continue
        if not validar_duracion(duracion):
            print("Duración inválida")
            continue
        if not validar_acceso_piscina(acceso):
            print("Acceso a piscina inválido")
            continue
        if not validar_incluye_clases(clases):
            print("Incluye clases inválido")
            continue
        if not validar_horario(horario):
            print("Horario inválido")
            continue
        if not validar_precio(precio):
            print("Precio inválido")
            continue
        if not validar_cupos(cupos_val):
            print("Cupos inválidos")
            continue
        
        if agregar_plan(codigo, nombre, tipo, duracion, acceso.lower() == 's', clases.lower() == 's', horario, precio, cupos_val):
            print("Plan agregado")
        else:
            print("El código ya existe")
    elif opcion == 5:
        codigo = input("Ingrese código del plan: ")
        if eliminar_plan(codigo):
            print("Plan eliminado")
        else:
            print("El código no existe")
    elif opcion == 6:
        print("Programa finalizado.")
        break