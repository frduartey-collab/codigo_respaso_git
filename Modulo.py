# validar_codigo(codigo): No vacío, no espacios, no existente previamente. Retorna True/False.
# • validar_nombre(nombre): No vacío, no espacios. Retorna True/False.
# • validar_categoria(categoria): No vacío, no espacios. Retorna True/False.
# • validar_precio(precio): Entero mayor que cero. Retorna True/False.
# • validar_disponible(opcion): Valida 's' o 'n' y convierte internamente a True/False. Retorna
# True/False.
# • validar_stock(stock): Entero mayor o igual a cero. Retorna True/False.
# • validar_vendidos(vendidos): Entero mayor o igual a cero. Retorna True/False.
# Función de Transacción:

productos_list = []
inventario_list = []


def validar_inventario(inventario):
    if not inventario >= 0:
        print("-ERROR Cantidad debe ser mayor o igual a 0u-")
        return False

    return True


def validar_disponible(disponible):
    if not disponible in ["SI", "NO"]:
        print("-ERROR debe ingresar Si o No-")
        return False

    return True


def validar_precio(precio):
    if not precio > 0:
        print("-ERROR precio debe ser mayor a $0-")
        return False

    return True


def validar_texto(texto):
    if len(texto.strip()) == 0:
        print("-Error ingrese datos para continuar-")
        return False

    if " " in texto:
        print("-ERROR no puede contener espacios-")
        return False

    return True


def validar_codigo(codigo):
    for producto in productos_list:
        if producto["codigo"] == codigo:
            print("-ERROR codigo ya se encuentra registrado")
            return False

    if len(codigo.strip()) == 0:
        print("-ERROR ingrese datos para continuar-")
        return False

    return True


def imprimir_producto(producto):
    dispo = "Disponible" if producto["disponible"] == True else "No-Disponible"
    print(f"""
=========Producto========
Nombre: {producto["nombre"]}
Categoria: {producto["categoria"]}
Precio: ${producto["precio"]}
Disponible: {dispo}
=========================""")


def imprimir_inventario(producto):
    print(
        f"Codigo: {producto["codigo"]} [Stock:{producto["stock"]} / Vendidos:{producto["vendidos"]}]"
    )


def stock_por_categoria():
    if (len(productos_list)) == 0:
        print("-No hay registro de datos hasta el momento-")
    else:
        print("\n---Stock por categoria---")
        categoria = str(input("Ingrese [Categoria] del producto: ")).strip().upper()
        while not validar_texto(categoria):
            categoria = str(input("Ingrese [Categoria] del producto: ")).strip().upper()
        bandera_stock = False
        for producto in productos_list:
            if producto["categoria"] == categoria:
                bandera_stock = True
                imprimir_inventario(producto)
        if bandera_stock == False:
            print(f"-No hay registro de categoria: {categoria}-")


def buscar_por_precio():
    if (len(productos_list)) == 0:
        print("-No hay registro de datos hasta el momento-")
    else:
        print("\n---Buscar por rango de precios---")
        while True:
            try:
                min = int(input("Ingrese Rango minimo de busqueda: "))
                while not validar_precio(min):
                    min = int(input("Ingrese Rango minimo de busqueda: "))
                break
            except:
                print("-ERROR minimo debe ser un Numero-")
        while True:
            try:
                max = int(input("Ingrese rango maximo de busqueda: "))
                while not validar_precio(max):
                    max = int(input("Ingrese rango maximo de busqueda: "))
                break
            except:
                print("-ERROR maximo debe ser un Numero-")
        bandera_rango_precios = False
        for producto in productos_list:
            if min <= producto["precio"] <= max:
                bandera_rango_precios == True
                imprimir_producto(producto)
        if bandera_rango_precios == False:
            print("-No hay registro de producto en rango de precios-")


def actualizar_precio():
    if (len(productos_list)) == 0:
        print("-No hay registro de datos hasta el momento-")
    else:
        print("\n---Actualizar precio de producto---")
        codigo = str(input("Ingrese codigo de producto: ")).strip().upper()
        while not validar_codigo(codigo):
            codigo = str(input("Ingrese codigo de producto: ")).strip().upper()
        bandera_actualizar_precio = False
        for producto in productos_list:
            if producto["codigo"] == codigo:
                bandera_actualizar_precio = True
                while True:
                    try:
                        precio = int(input("Ingrese nuevo $Precio del producto: "))
                        while not validar_precio(precio):
                            precio = int(input("Ingrese nuevo $Precio del producto: "))
                        break
                    except:
                        print("-ERROR Precio debe ser un numero-")
                producto["precio"] = precio
        if bandera_actualizar_precio == False:
            print(f"-No hay registro de codigo: {codigo}-")


def agregar_producto():
    print("\n---Agregar producto---")
    codigo = str(input("Ingrese codigo de producto: ")).strip().upper()
    while not validar_codigo(codigo):
        codigo = str(input("Ingrese codigo de producto: ")).strip().upper()
    nombre = str(input("Ingrese Nombre del producto: ")).strip().upper()
    while not validar_texto(nombre):
        nombre = str(input("Ingrese Nombre del producto: ")).strip().upper()
    categoria = str(input("Ingrese [Categoria] del producto: ")).strip().upper()
    while not validar_texto(categoria):
        categoria = str(input("Ingrese [Categoria] del producto: ")).strip().upper()
    while True:
        try:
            precio = int(input("Ingrese $Precio del producto: "))
            while not validar_precio(precio):
                precio = int(input("Ingrese $Precio del producto: "))
            break
        except:
            print("-ERROR Precio debe ser un numero-")
    disponible = str(input("""
¿Producto esta disponible?
        Si/No: """)).strip().upper()
    while not validar_disponible(disponible):
        disponible = str(input("""
¿Producto esta disponible?
        Si/No: """)).strip().upper()
    esta_disponible = True if disponible == "SI" else False
    while True:
        try:
            stock = int(input("Ingrese [STOCK] de producto: "))
            while not validar_inventario(stock):
                stock = int(input("Ingrese [STOCK] de producto: "))
            break
        except:
            print("-ERROR stock debe ser un numero-")
    while True:
        try:
            vendidos = int(input("Ingrese cantidad vendida: "))
            while not validar_inventario(vendidos):
                vendidos = int(input("Ingrese cantidad vendida: "))
            break
        except:
            print("-ERROR Cantidad debe ser un numero-")
    producto = {
        "codigo": codigo,
        "nombre": nombre,
        "categoria": categoria,
        "precio": precio,
        "disponible": esta_disponible,
        "stock": stock,
        "vendidos": vendidos,
    }

    productos_list.append(producto)
    print("...Producto agregado con exito a la lista...")


def eliminar_producto():
    if (len(productos_list)) == 0:
        print("-No hay registro de datos hasta el momento-")
    else:
        print("---Eliminar producto de lista---")
        codigo = str(input("Ingrese codigo de producto a eliminar: ")).strip().upper()
        while not validar_codigo(codigo):
            codigo = (
                str(input("Ingrese codigo de producto a eliminar: ")).strip().upper()
            )
        bandera_eliminar = False
        for producto in productos_list:
            if producto["codigo"] == codigo:
                bandera_eliminar = True
                productos_list.remove(producto)
                print(f"¡¡...Producto: {codigo} eliminado con exito...!!")
        if bandera_eliminar == False:
            print(f"-No hay registro de codigo: {codigo}-")


def mostrar_productos():
    if (len(productos_list)) == 0:
        print("-No hay registro de datos hasta el momento-")
    else:
        print("---Productos en lista---")
        for producto in productos_list:
            imprimir_producto(producto)


def data_test():
    producto1 = {
        "codigo": "PD00",
        "nombre": "MOUSE",
        "categoria": "PERIFERICO",
        "precio": 9999,
        "disponible": True,
        "stock": 19,
        "vendidos": 23,
    }

    producto2 = {
        "codigo": "PD01",
        "nombre": "PELUCHE",
        "categoria": "JUGUETE",
        "precio": 2212,
        "disponible": False,
        "stock": 192,
        "vendidos": 233,
    }
    productos_list.append(producto1)
    productos_list.append(producto2)
