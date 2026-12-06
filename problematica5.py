"""
Universidad Nacional Abierta y a Distancia
Escuela de Ciencias Básicas Tecnología e Ingeniería ECBTI
Ingeniería de Sistemas
Fundamentos de Programación
Carlos Mauricio Gómez Contreras
1090526484
Curso: 213022_803
Código Fuente: autoría propia

"""
print("***Bienvenido al sistema para calculo de jornadas laborales***")
print("************************SOFTCAJOL**************************")
print("por favor ingrese las horas laboradas por cada empleado")

umbral_horas = 40
#lista dias
dias = ["lunes", "martes", "miércoles", "jueves", "viernes"]

# Función para el calculo el total y clasifica, suma de horas
def calcular_jornada(fila):
    total = sum(fila[1:])          
    if total > umbral_horas:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total, clasificacion

# Matriz nombre de cuatro empleados
matriz_empleados = [["andres"], ["carlos"], ["mauricio"], ["gomez"]]

# ciclo for para el calculo de horas de cada fila
for fila in matriz_empleados:
    print("Empleado:", fila[0])
    for dia in dias:
        while True:
            try:
                horas_dia = float(input("  Horas laboradas " + dia + ": "))
                if 0 <= horas_dia <= 24:
                    break
                print("  Por favor ingrese un valor entre 0 y 24.")
            except ValueError:
                print("  Por favor ingrese datos válidos (solo números).")
        fila.append(horas_dia)

# imprime el resultado general del resumen de horas semanales
print("\nRESUMEN DE HORAS SEMANALES POR EMPLEADO")
for fila in matriz_empleados:
    total, clasificacion = calcular_jornada(fila)
    print(f"{fila[0]} | Total horas: {total} | Jornada: {clasificacion}")