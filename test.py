import Modulo as mm

while True:
    try:
        stock = int(input("Ingrese [STOCK] de producto: "))
        while not mm.validar_inventario(stock):
            stock = int(input("Ingrese [STOCK] de producto: "))
        break
    except:
        print("-ERROR stock debe ser un numero-")
while True:
    try:
        vendidos = int(input("Ingrese cantidad vendida: "))
        while not mm.validar_inventario(vendidos):
            vendidos = int(input("Ingrese cantidad vendida: "))
        break
    except:
        print("-ERROR Cantidad debe ser un numero-")
