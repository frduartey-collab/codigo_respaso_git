import os
import Modulo as mm

opmenu = ""

while True:
    os.system("cls")
    opmenu = str(input("Ingrese opmenu:"))

    match opmenu:
        case "1":
            os.system("cls")
            mm.stock_por_categoria()
            os.system("pause")
        case "2":
            os.system("cls")
            mm.buscar_por_precio()
            os.system("pause")
        case "3":
            os.system("cls")
            mm.actualizar_precio()
            os.system("pause")
        case "4":
            os.system("cls")
            mm.agregar_producto()
            os.system("pause")
