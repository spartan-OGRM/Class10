
# Código para clasificar registros con formato "nombre:puntaje"

# Lista de cadenas con el formato solicitado
datos = ["Ana:8.5", "Luis:6", "Mia:9.2", "Joel:4.7"]

# Lista para almacenar los nombres de los alumnos aprobados
aprobados = []

# Acumulador para sumar los puntajes
suma = 0.0

# Recorremos cada registro en la lista de datos
for registro in datos:

    # Separamos el nombre y el puntaje usando ":" como separador
    nombre, texto = registro.split(":")

    # Convertimos el puntaje de texto a número decimal
    puntaje = float(texto)

    # Sumamos el puntaje al acumulador
    suma += puntaje

    # Si el puntaje es mayor o igual a 6, consideramos al alumno aprobado
    if puntaje >= 6:
        aprobados.append(nombre)

# Calculamos el promedio de los puntajes
promedio = suma / len(datos)

# Imprimimos el promedio redondeado a dos decimales
print("Promedio:", round(promedio, 2))

# Mostramos cuántos alumnos aprobaron de la cantidad total
print("Aprobados:", len(aprobados), "de", len(datos))

## uso IA: solo para q me ayudara a entender el debuger 

