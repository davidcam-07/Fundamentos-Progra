# Fundamentos-Proga Proyecto Monitor de Criptomonedas
Mi github de la clase de Fundamentos de la programación.
Las criptomonedas son conocidas por ser un activo financiero que es de los más volatiles existentes, lo que significa que de un minuto a otro puede haber un cambio grande en su valor, lo que hace que si quieres visualizar varias monedas termines cansado de tener varias graficas abiertas, o no podrás prestarle la atención necesaria a cada una. Este proyecto lo hago porque me interesa poder ver datos en tiempo real con un equipo hecho pro mí, así como ver el análisis de tendencias en una interfaz visual y aplicar algunos de los conocimientos de POO que ya tengo. Esto tiene el fin de poder ayudar a una persona a monitorear el valor de su portafolio y recibir alertas cuando un valor cruce cierto precio marcado.

**ALGORITMO**
```text
Entradas

- Archivo inversiones.txt: una línea por criptomoneda con el formato nombre, id_api,precio_compra
- Precios de la API de CoinGecko: el precio diario de cada criptomoneda en los últimos 7 días.
- Opción del menú: un número del 1 al 8 que escribe el usuario.
- Texto de búsqueda: el nombre (o el inicio del nombre) de una criptomoneda, que se pide en la opción 6.
Procesos

Procesos
Inicio
1.  Leer el archivo inversiones.txt y guardar sus datos en 4 listas:
    nombres, ids de la API, inversiones y precios de compra
2.  Si el archivo no existe o está mal escrito:
    2.1. Mostrar un mensaje de error
    2.2. Terminar el programa
3.  Calcular la inversión total sumando todos los montos de la lista
4.  Calcular el porcentaje que representa cada monto respecto al total
5.  Calcular la mayor inversión individual
6.  Consultar a la API los precios de los últimos 7 días de cada criptomoneda
    y armar la matriz de precios (una fila por criptomoneda, una columna
    por día)
7.  Si no se pudieron obtener los precios:
    7.1. Mostrar un mensaje indicando que la opción 5 no tendrá datos
8.  Si se obtuvieron los precios:
    8.1. Tomar el último precio de cada fila como precio actual
    8.2. Calcular la ganancia o pérdida de cada criptomoneda
    8.3. Si el precio actual es mayor al precio de compra, mostrar que va
         en ganancia
    8.4. Si el precio actual es menor al precio de compra, mostrar que va
         en pérdida
    8.5. Si el precio actual es igual al precio de compra, mostrar que no
         hay cambios
9.  Mostrar el menú de opciones
10. Leer la opción del usuario y quitarle los espacios
11. Si la opción es 1:
    11.1. Mostrar el monto invertido en cada criptomoneda
12. Si la opción es 2:
    12.1. Mostrar el porcentaje del portafolio de cada criptomoneda
13. Si la opción es 3:
    13.1. Mostrar la inversión total
14. Si la opción es 4:
    14.1. Mostrar la mayor inversión individual
15. Si la opción es 5:
    15.1. Si no hay datos de precios, mostrar un mensaje de aviso
    15.2. Si hay datos de precios, mostrar la matriz como una tabla
    15.3. Calcular el precio promedio de cada criptomoneda
    15.4. Comparar el último precio contra el primero de cada fila:
          al alza, a la baja o estable
    15.5. Mostrar la tendencia y el precio promedio de cada criptomoneda
16. Si la opción es 6:
    16.1. Pedir al usuario el nombre de una criptomoneda
    16.2. Quitar los espacios al texto y pasarlo a minúsculas
    16.3. Buscar la primera criptomoneda cuyo nombre empiece con ese texto
    16.4. Si no se encontró, mostrar un mensaje indicándolo
    16.5. Si se encontró, mostrar su inversión y su porcentaje
    16.6. Si se encontró y hay datos de precios, mostrar también su precio
          actual y su tendencia
17. Si la opción es 7:
    17.1. Escribir en el archivo reporte.txt la inversión total, la mayor
          inversión y el detalle de cada criptomoneda
    17.2. Escribir en el archivo el estado de cada criptomoneda en el
          mercado, si hay datos de precios
    17.3. Si se pudo guardar el archivo, mostrar un mensaje de confirmación
18. Si la opción es 8:
    18.1. Mostrar un mensaje de despedida
19. Si la opción no es ninguna de las anteriores:
    19.1. Mostrar un mensaje de opción no válida
20. Repetir desde el paso 9 mientras la opción no sea 8
Fin

Salidas
- En pantalla:
   -Precio actual y ganancia o pérdida de cada criptomoneda (al iniciar).
   -Monto invertido en cada criptomoneda.
   -Porcentaje del portafolio de cada criptomoneda.
   -Inversión total.
   -Mayor inversión individual.
   -Tabla con el historial de precios de los últimos 7 días, junto con la tendencia y el precio promedio de cada criptomoneda.
   -Resumen de la criptomoneda buscada.
   -Mensajes de aviso o de error cuando algo no se puede hacer.
- Archivo reporte.txt: reporte del portafolio generado con la opción 7.
```
## Archivos del repositorio
| Archivo | Descripción |
|---|---|
| `Portafolio_Criptos.py` | Programa principal. |
| `inversiones.txt` | Archivo de **entrada**: las inversiones que lee el programa. |
| `reporte.txt` | Archivo de **salida**: ejemplo del reporte que genera la opción 7. |
| `README.md` | Documentación del proyecto. |
| `.gitignore` | Configuración de Git para no subir archivos temporales de Python. |

## Cómo ejecutarlo

1. Tener instalado Python 3. El programa solo usa bibliotecas estándar, no hay que instalar nada.
2. Descargar el repositorio y abrir una terminal **en la carpeta donde están los archivos**, porque el programa busca `inversiones.txt` ahí.
3. Ejecutar:

   ```
   python Portafolio_Criptos.py
   ```

   (En algunos sistemas el comando es `python3`.)

Notas:

- **Se necesita internet** para consultar los precios. Sin conexión el programa sigue funcionando: muestra un aviso y las opciones que no dependen de los precios (1, 2, 3, 4, 7 y 8) se pueden usar normalmente.
- **API key (opcional):** por defecto `API_KEY = "TU_API_KEY"`, y en ese caso se usa la API pública de CoinGecko sin llave, que tiene límites de consultas más estrictos. Quien tenga una llave gratuita del plan Demo puede escribirla en esa constante.
- 
## Funciones del API de Python utilizadas

| Función | Para qué se usa | Referencia |
|---|---|---|
| `urllib.request.urlopen(url, timeout)` | Abre la dirección de la API de CoinGecko y permite leer la respuesta. | [Documentación](https://docs.python.org/3/library/urllib.request.html#urllib.request.urlopen) |
| `json.loads(texto)` | Convierte la respuesta de la API (texto JSON) en listas y diccionarios de Python. | [Documentación](https://docs.python.org/3/library/json.html#json.loads) |
| `open(archivo, modo, encoding)` | Abre `inversiones.txt` para leerlo (`"r"`) y `reporte.txt` para escribirlo (`"w"`), dentro de un `with` para que se cierre solo. | [Documentación](https://docs.python.org/3/library/functions.html#open) |
| `str.split(separador)` | Divide cada línea del archivo en sus partes usando la coma. | [Documentación](https://docs.python.org/3/library/stdtypes.html#str.split) |
| `str.startswith(prefijo)` | Revisa si el nombre de una criptomoneda empieza con el texto buscado. | [Documentación](https://docs.python.org/3/library/stdtypes.html#str.startswith) |
| `str.center(ancho)` | Centra el nombre de la criptomoneda en el título del resumen. | [Documentación](https://docs.python.org/3/library/stdtypes.html#str.center) |
| `sys.exit(mensaje)` | Muestra un mensaje de error y termina el programa cuando no se puede leer `inversiones.txt`. | [Documentación](https://docs.python.org/3/library/sys.html#sys.exit) |
