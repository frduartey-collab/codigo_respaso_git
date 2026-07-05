import Modulo as mm

productos_list = []

producto = {
    "codigo": "PD00",
    "nombre": "CACA",
    "categoria": "EXCREMENTO",
    "precio": 19990,
    "disponible": True,
}

productos_list.append(producto)
mm.stock_por_categoria(productos_list)
