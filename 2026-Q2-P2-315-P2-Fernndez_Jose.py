import os
import json
import csv

DIRECTORIO_ACTUAL = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_JSON = os.path.join(DIRECTORIO_ACTUAL, "Almacen.json")

def cargar_datos():
    datos_iniciales = [
        {"id": 1, "Nombre": "Leche entera", "Categoria": "Lacteos", "Precio": 1850.0, "Stock": 25},
        {"id": 2, "Nombre": "Arroz Largo Fino", "Categoria": "Almacen", "Precio": 2400.0, "Stock": 18},
        {"id": 3, "Nombre": "Gaseosa Cola 2.25L", "Categoria": "Bebidas", "Precio": 3200.0, "Stock": 12},
    ]
    try:
        if os.path.exists(ARCHIVO_JSON):
            with open(ARCHIVO_JSON, "r", encoding="utf-8") as archivo:
                contenido = archivo.read().strip()
                if contenido:
                    return json.loads(contenido)
        
        with open(ARCHIVO_JSON, "w", encoding="utf-8") as archivo:
            json.dump(datos_iniciales, archivo, indent=4, ensure_ascii=False)
        return datos_iniciales
    except Exception as e:
        print(f"Error al cargar los datos: {e}")
        return []
    
def guardar_datos(lista_productos):
    try:
        with open(ARCHIVO_JSON, "w", encoding="utf-8") as archivo:
            json.dump(lista_productos, archivo, indent=4, ensure_ascii=False)
            print("Productos guardados con éxito.")
    except Exception as e:
        print(f"Error al guardar los datos: {e}")

def listar_productos(lista_productos):
    if not lista_productos:
        print("No hay productos para mostrar.")
        return
    
    print("\nListado de productos:")  # CORREGIDO: Movido antes del return
    for producto in lista_productos:
        print(f"ID: {producto['id']} | Nombre: {producto['Nombre']}")
        print(f"Categoría: {producto['Categoria']}")
        print(f"Precio: ${producto['Precio']:.2f}")
        print(f"Stock: {producto['Stock']}")
        print("-" * 40)

def agregar_producto(lista_productos):
    print("\n--- AGREGAR NUEVO PRODUCTO ---")
    nuevo_id = max([producto['id'] for producto in lista_productos]) + 1 if lista_productos else 1
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    
    # CORREGIDO: Validación de errores de entrada (ValueError)
    try:
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))
    except ValueError:
        print("Error: El precio y el stock deben ser números válidos.")
        return

    if precio < 0 or stock < 0:
        print("Error: El precio y el stock deben ser valores positivos.")
        return
    
    nuevo_producto = {
        "id": nuevo_id,
        "Nombre": nombre,
        "Categoria": categoria,
        "Precio": precio,
        "Stock": stock
    }
    lista_productos.append(nuevo_producto)
    guardar_datos(lista_productos)
    print("Producto agregado con éxito.")

def buscar_producto(lista_productos):
    print("\n--- BUSCAR PRODUCTO ---")
    buscar = input("Ingrese el nombre o categoría del producto a buscar: ").strip().lower()
    encontrados = [producto for producto in lista_productos if buscar in producto['Nombre'].lower() or buscar in producto['Categoria'].lower()]
    if encontrados:
        listar_productos(encontrados)
    else:
        print(f"No se encontraron productos coincidentes.")
    
def modificar_stock(lista_productos):
    print("\n--- MODIFICAR PRODUCTO ---")
    try:
        id_modificar = int(input("Ingrese el ID del producto a modificar: "))
    except ValueError:
        print("Error: El ID debe ser un número entero.")
        return

    producto_encontrado = next((producto for producto in lista_productos if producto['id'] == id_modificar), None)
    if not producto_encontrado:
        print(f"No se encontró ningún producto con ID {id_modificar}.")
        return

    print(f"Producto encontrado: {producto_encontrado['Nombre']}")
    
    # CORREGIDO: Captura de datos y asignación real de modificaciones
    input_stock = input(f"Nuevo stock (actual: {producto_encontrado['Stock']}) [Presione Enter para no cambiar]: ").strip()
    input_categoria = input(f"Nueva categoría (actual: {producto_encontrado['Categoria']}) [Presione Enter para no cambiar]: ").strip()
    input_precio = input(f"Nuevo precio (actual: {producto_encontrado['Precio']}) [Presione Enter para no cambiar]: ").strip()
    
    try:
        if input_stock:
            producto_encontrado['Stock'] = int(input_stock)
        if input_categoria:
            producto_encontrado['Categoria'] = input_categoria
        if input_precio:
            producto_encontrado['Precio'] = float(input_precio)
            
        if producto_encontrado['Stock'] < 0 or producto_encontrado['Precio'] < 0:
            print("Error: El stock y precio no pueden ser negativos.")
            return
            
    except ValueError:
        print("Error: Los valores numéricos ingresados no son válidos.")
        return

    guardar_datos(lista_productos)
    print("Producto modificado con éxito.")

def eliminar_producto(lista_productos):
    print("\n--- ELIMINAR PRODUCTO ---")
    try:
        id_eliminar = int(input("Ingrese el ID del producto a eliminar: "))
    except ValueError:
        print("Error: El ID debe ser un número entero.")
        return

    producto_encontrado = next((producto for producto in lista_productos if producto['id'] == id_eliminar), None)
    if not producto_encontrado:
        print(f"No se encontró ningún producto con ID {id_eliminar}.")
        return

    lista_productos.remove(producto_encontrado)
    guardar_datos(lista_productos)
    print("Producto eliminado con éxito.")

def mostrar_producto_por_categoria(lista_productos):
    print("\n--- MOSTRAR PRODUCTOS POR CATEGORÍA ---")
    categoria_buscar = input("Ingrese la categoría a filtrar: ").strip().lower()
    filtrados = [producto for producto in lista_productos if producto['Categoria'].lower() == categoria_buscar]
    
    if filtrados:
        listar_productos(filtrados)
    else:
        print(f"No se encontraron productos en la categoría '{categoria_buscar}'.")
    # CORREGIDO: Se eliminó el bloque duplicado de estadísticas que estaba aquí abajo.

def mostrar_estadisticas(lista_productos):
    if not lista_productos:
        print("No hay productos para mostrar estadísticas.")
        return
    
    total_productos = len(lista_productos)
    total_stock = sum(producto['Stock'] for producto in lista_productos)
    print(f"\nEstadísticas:")
    print(f"Total de productos: {total_productos}")
    print(f"Total de stock: {total_stock}")

    categorias = {}
    for producto in lista_productos:
        cat = producto['Categoria']
        categorias[cat] = categorias.get(cat, 0) + 1

    print(f"Categorías presentes:")
    for categoria, cantidad in categorias.items():
        print(f"  {categoria}: {cantidad}")
    print("-" * 40)

def exportar_a_csv(lista_productos):
    if not lista_productos:
        print("No hay productos para exportar.")
        return

    nombre_archivo = input("Ingrese el nombre del archivo CSV (sin extensión): ").strip()
    if not nombre_archivo:
        print("Error: El nombre del archivo no puede estar vacío.")
        return

    ruta_archivo = os.path.join(DIRECTORIO_ACTUAL, f"{nombre_archivo}.csv")
    
    try:
        with open(ruta_archivo, mode='w', newline='', encoding='utf-8') as archivo_csv:
            campos = ['id', 'Nombre', 'Categoria', 'Precio', 'Stock']
            escritor_csv = csv.DictWriter(archivo_csv, fieldnames=campos)
            escritor_csv.writeheader()
            escritor_csv.writerows(lista_productos)
        print(f"Datos exportados exitosamente a '{ruta_archivo}'.")
    except Exception as e:
        print(f"Error al exportar los datos: {e}")

def mostrar_menu():
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Listar productos")
    print("2. Agregar producto")
    print("3. Buscar producto por nombre/categoría")
    print("4. Modificar producto (Stock/Precio/Categoría)")
    print("5. Eliminar producto")
    print("6. Mostrar productos por categoría")
    print("7. Mostrar estadísticas")
    print("8. Exportar a CSV")
    print("9. Guardar y Salir")

def menu_principal():
    lista_productos = cargar_datos()
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == '1':
            listar_productos(lista_productos)
        elif opcion == '2':
            agregar_producto(lista_productos)
        elif opcion == '3':
            buscar_producto(lista_productos)
        elif opcion == '4':
            modificar_stock(lista_productos)
        elif opcion == '5':
            eliminar_producto(lista_productos)
        elif opcion == '6':
            mostrar_producto_por_categoria(lista_productos)
        elif opcion == '7':
            mostrar_estadisticas(lista_productos)
        elif opcion == '8':
            exportar_a_csv(lista_productos)
        elif opcion == '9':
            guardar_datos(lista_productos)
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    menu_principal()