# DIEGO QUISQUE
# Ejercicio Final de Operadores

# Creo los datos Datos del estudiante ingresados por el sistema
nombre_estudiante = "Laura Gómez"
promedio = 78
matricula_pagada = True
activo = True

# Creo los Datos institucionales
estudiante_registrado = nombre_estudiante  # misma referencia
registro_oficial = nombre_estudiante  # misma referencia (podría ser otro objeto si se copiara)
alumnos_autorizados = ["Laura Gómez", "Carlos Méndez", "Ana Ruiz"]

# Realizo la Validaciones
promedio_valido = promedio >= 75  # Comparación
estado_valido = matricula_pagada and activo  # Lógicos
mismo_registro = estudiante_registrado is registro_oficial  # Identidad
autorizado = nombre_estudiante in alumnos_autorizados  # Pertenencia

# Muestro el Resultados
print("¿Promedio válido?", promedio_valido)
print("¿Estado de cuenta y activo?", estado_valido)
print("¿Mismo registro oficial?", mismo_registro)
print("¿Está autorizado?", autorizado)

# Creo el Resultado final combinado (opcional) y yo hice por si acaso porque tuve duda de esta parte
if promedio_valido and estado_valido and autorizado:
    print(f"\n✅ {nombre_estudiante} está APROBADO para inscribirse.")
else:
    print(f"\n❌ {nombre_estudiante} NO cumple con todos los requisitos.")