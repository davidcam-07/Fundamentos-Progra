import urllib.request
import json
import sys

API_KEY = "TU_API_KEY"  # placeholder
DIAS = 7 #Los ultimos 7 dias se piden a la API 
ARCHIVO_REPORTE = "reporte.txt" #Archivo donde se guarda el reporte del portafolio
ARCHIVO_INVERSIONES = "inversiones.txt" #Archivo de donde se leen las inversiones

def calcular_total(lista_montos):
    total = 0
    for monto in lista_montos:
        total = total + monto
    return total

def calcular_porcentaje(monto, total):
    return (monto / total) * 100
    
def calcular_porcentajes(lista_montos, total):
    porcentajes = []
    for monto in lista_montos:
        porcentajes.append(calcular_porcentaje(monto, total))
    return porcentajes

def calcular_mayor_inversion(lista_montos):
    mayor = lista_montos[0]
    for monto in lista_montos:
        if monto > mayor:
            mayor = monto
    return mayor
    
def calcular_promedio(fila):
    suma = 0
    for precio in fila:
        suma = suma + precio
    return suma / len(fila)

def calcular_ganancia(inversion, precio_compra, precio_actual):
    valor_actual = inversion * (precio_actual / precio_compra)
    return valor_actual - inversion
    
def cargar_inversiones(nombre_archivo): # Lee el archivo y regresa 4 listas: nombres, ids de la API, inversiones y precios de compra
    lista_nombres = []
    lista_ids = []
    lista_inversiones = []
    lista_compras = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8-sig") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if linea != "":
                    partes = linea.split(",")
                    lista_nombres.append(partes[0].strip())
                    lista_ids.append(partes[1].strip().lower())
                    lista_inversiones.append(float(partes[2]))
                    lista_compras.append(float(partes[3]))
    except (FileNotFoundError, ValueError, IndexError):
        return None
    if len(lista_nombres) == 0:
        return None
    return lista_nombres, lista_ids, lista_inversiones, lista_compras

def obtener_precios_historicos(id_cripto):
    # Pide a CoinGecko los precios diarios de los últimos DIAS días
    url = (f"https://api.coingecko.com/api/v3/coins/{id_cripto}/market_chart"
           f"?vs_currency=usd&days={DIAS}&interval=daily")
    # Si hay una key real se agrega, si no, se usa la API pública sin key para que corra igual
    if API_KEY != "TU_API_KEY":
        url = url + f"&x_cg_demo_api_key={API_KEY}"
    try:
        with urllib.request.urlopen(url, timeout=10) as respuesta:
            datos = json.loads(respuesta.read())
    except Exception as error:
        print(f"Error al consultar {id_cripto}: {error}")
        return None
    if "prices" not in datos:
        return None
    precios = []
    for punto in datos["prices"]:  # cada punto es [fecha, precio]
        precios.append(punto[1])
    return precios[-DIAS:]

def construir_matriz_precios(lista_ids):     # Matriz: una fila por criptomoneda, una columna por día
    matriz = []
    for id_cripto in lista_ids:
        fila = obtener_precios_historicos(id_cripto)
        if fila is None:
            return None
        matriz.append(fila)
    return matriz
    
def obtener_tendencia(fila):  # Compara el último precio contra el primero de la fila
    if fila[-1] > fila[0]:
        return "al alza"
    elif fila[-1] < fila[0]:
        return "a la baja"
    else:
        return "estable"

def mostrar_resumen_cripto(posicion, lista_nombres, lista_inversiones, lista_porcentajes, matriz):
    nombre = lista_nombres[posicion]
    print("\n" + "=" * 30)
    print(nombre.upper().center(30))
    print("=" * 30)
    print(f"Inversión: ${lista_inversiones[posicion]:.2f}")
    print(f"Porcentaje del portafolio: {lista_porcentajes[posicion]:.1f}%")
    if matriz is None:
        print("Precios no disponibles (sin conexión a la API).")
    else:
        fila = matriz[posicion]
        print(f"Precio actual: ${fila[-1]:.2f}")
        print(f"Tendencia: {obtener_tendencia(fila)}")

def buscar_cripto(texto, lista_nombres): # Limpia el texto (quita espacios y pasa a minúsculas) y busca una cripto
    texto = texto.strip().lower()
    if texto == "":
        return -1
    for i in range(len(lista_nombres)):
        nombre = lista_nombres[i].lower()
        if nombre.startswith(texto):
            return i
    return -1

def exportar_reporte(nombre_archivo, lista_nombres, lista_inversiones, lista_porcentajes,
                     total, mayor, lista_compras, matriz):
    # Escribe el reporte del portafolio en un archivo de texto. Regresa True si se pudo guardar.
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write("REPORTE DEL PORTAFOLIO\n")
            archivo.write("=" * 30 + "\n")
            archivo.write(f"Inversión total: ${total:.2f}\n")
            archivo.write(f"Mayor inversión individual: ${mayor:.2f}\n")
            archivo.write("\nDetalle por criptomoneda:\n")
            for i in range(len(lista_nombres)):
                archivo.write(f"{lista_nombres[i]}: ${lista_inversiones[i]:.2f} ({lista_porcentajes[i]:.1f}%)\n")
            archivo.write("\nEstado en el mercado:\n")
            if matriz is None:
                archivo.write("Precios no disponibles (sin conexión a la API).\n")
            else:
                for i in range(len(lista_nombres)):
                    precio_actual = matriz[i][-1]
                    ganancia = calcular_ganancia(lista_inversiones[i], lista_compras[i], precio_actual)
                    tendencia = obtener_tendencia(matriz[i])
                    archivo.write(f"{lista_nombres[i]}: precio actual ${precio_actual:.2f}, "
                                  f"tendencia {tendencia}, ganancia/pérdida {ganancia:+.2f} USD\n")
    except OSError as error:
        print(f"No se pudo guardar el reporte: {error}")
        return False
    return True

def mostrar_menu():
    print("\n--- Menú ---")
    print("1. Ver inversiones individuales")
    print("2. Ver porcentajes por activo")
    print("3. Ver inversión total")
    print("4. Ver la mayor inversión")
    print("5. Ver historial de precios")    
    print("6. Buscar criptomoneda por nombre")
    print("7. Exportar reporte a archivo")
    print("8. Salir")

def mostrar_inversiones(lista_nombres, lista_montos):
    for i in range(len(lista_nombres)):
        print(f"{lista_nombres[i]}: ${lista_montos[i]:.2f}")

def mostrar_porcentajes(lista_nombres, lista_porcentajes):
    for i in range(len(lista_nombres)):
        print(f"{lista_nombres[i]}: {lista_porcentajes[i]:.1f}%")

def mostrar_total(total):
    print(f"Inversión total: ${total:.2f}")

def mostrar_mayor_inversion(mayor):
    print(f"La mayor inversión individual es de: ${mayor:.2f}")

def mostrar_ganancias(lista_nombres, lista_inversiones, lista_compras, matriz):
    print("\nEstado actual de tus inversiones:")
    for i in range(len(lista_nombres)):
        precio_actual = matriz[i][-1]  # último día = precio más reciente
        ganancia = calcular_ganancia(lista_inversiones[i], lista_compras[i], precio_actual)
        print(f"{lista_nombres[i]}: precio actual ${precio_actual:.2f}")
        if precio_actual > lista_compras[i]:
            print(f"  Va en ganancia: +${ganancia:.2f}")
        elif precio_actual < lista_compras[i]:
            print(f"  Va en pérdida: -${abs(ganancia):.2f}")
        else:
            print("  Sin cambios.")

def mostrar_historial(lista_nombres, matriz):
    print("\nHistorial de precios en USD (el último día es el más reciente)")
    encabezado = " " * 10
    for dia in range(len(matriz[0])):
        etiqueta = "Día " + str(dia + 1)
        encabezado = encabezado + f"{etiqueta:>11}"
    print(encabezado)
    for i in range(len(matriz)):
        linea = f"{lista_nombres[i]:<10}"
        for j in range(len(matriz[i])):
            linea = linea + f"{matriz[i][j]:>11.2f}"
        print(linea)

def mostrar_tendencias(lista_nombres, matriz):
    print("\nTendencia en el periodo:")
    for i in range(len(matriz)):
        promedio = calcular_promedio(matriz[i])
        tendencia = obtener_tendencia(matriz[i])
        print(f"{lista_nombres[i]}: {tendencia} (precio promedio ${promedio:.2f})")

# MAIN: Las criptomonedas y sus montos se leen del archivo inversiones.txt
datos = cargar_inversiones(ARCHIVO_INVERSIONES)
if datos is None:
    sys.exit(f"No se pudo leer {ARCHIVO_INVERSIONES}. Revisa que exista y tenga el formato correcto.")
nombres, ids_api, inversiones, precios_compra = datos
inversion_total = calcular_total(inversiones)
porcentajes = calcular_porcentajes(inversiones, inversion_total)
mayor_inversion = calcular_mayor_inversion(inversiones)

# Consulta del precio actual al iniciar el programa y general la matrizz de precios de las 3 criptos y los DIAS
print("Consultando precios en CoinGecko...")
matriz_precios = construir_matriz_precios(ids_api)
if matriz_precios is None:
    print("No se pudieron obtener los precios. La opción 5 no tendrá datos.")
else:
    mostrar_ganancias(nombres, inversiones, precios_compra, matriz_precios)

opcion = ""
while opcion != "8":
    mostrar_menu()
    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        mostrar_inversiones(nombres, inversiones)
    elif opcion == "2":
        mostrar_porcentajes(nombres, porcentajes)
    elif opcion == "3":
        mostrar_total(inversion_total)
    elif opcion == "4":
        mostrar_mayor_inversion(mayor_inversion)
    elif opcion == "5":
        if matriz_precios is None:
            print("No hay datos de precios disponibles.")
        else:
            mostrar_historial(nombres, matriz_precios)
            mostrar_tendencias(nombres, matriz_precios)
    elif opcion == "6":
        texto = input("¿Que criptomoneda quieres buscar?: ")
        posicion = buscar_cripto(texto, nombres)
        if posicion == -1:
            print(f"No se encontró '{texto.strip().title()}' en tu portafolio.")
        else:
            mostrar_resumen_cripto(posicion, nombres, inversiones, porcentajes, matriz_precios)
    elif opcion == "7":
        guardado = exportar_reporte(ARCHIVO_REPORTE, nombres, inversiones, porcentajes,
                                    inversion_total, mayor_inversion, precios_compra, matriz_precios)
        if guardado:
            print(f"Reporte guardado en {ARCHIVO_REPORTE}")
    elif opcion == "8":
        print("Saliendo del programa")
    else:
        print("Opción no válida, intenta de nuevo.")        
    else:
        print("Opción no válida, intenta de nuevo.")
