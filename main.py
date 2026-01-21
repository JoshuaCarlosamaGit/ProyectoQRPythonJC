import random
import pyqrcode


detalle_Compras = [[],[],[],[],[],[]]

def menu_Opciones():
    print("¿Que acción desea realizar?")
    print("*    1) Registrar pedidos")
    print("*    2) Mostrar pedidos")
    print("*    3) Mostra detalle de un pedido")
    print("*    4) Eliminar pedido")
    print("*    5) Salir del sistema")
    return int(input("Ingrese la opcion: "))

def ingresar_Pedido():
    print("Ingresar los datos del cliente")
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    telefono = input("Teléfono: ")
    direccion = input("Dirección: ")
    detalle_Compras[0].append(nombre)
    detalle_Compras[1].append(apellido)
    detalle_Compras[2].append(telefono)
    detalle_Compras[3].append(direccion)
    detalle_Compras[4].append(random.randrange(1000,9999))
    print("Seleccione el paquete ofimático a contratar")
    print("1) OPCIÓN 1: PC + Monitor = $500")
    print("2) OPCIÓN 2: PC + Monitor 4K = $2000")
    print("3) OPCIÓN 3: Laptop UltraProIA = $1500")
    print("4) OPCIÓN 4: Workstarion Servidor = $3000")

    opcion = int(input("Ingrese la opcion: "))
    if opcion == 1:
        detalle_Compras[5].append(500+(0.15*500))
    if opcion == 2:
        detalle_Compras[5].append(500+(0.15*2000))
    if opcion == 3:
        detalle_Compras[5].append(500+(0.15*1500))
    if opcion == 4:
        detalle_Compras[5].append(500+(0.15*3000))
    
    print("Pedido registrado exitosamente")

def mostrar(i):
    print("Datos del cliente: ")
    print("* Nombre: ",detalle_Compras[0][i])
    print("* Apellido: ",detalle_Compras[1][i])
    print("* Teléfono: ",detalle_Compras[2][i])
    print("* Dirección: ",detalle_Compras[3][i])
    print("* Código de pedido: ",detalle_Compras[4][i])
    print("* Total a pagar con IVA: ",detalle_Compras[5][i])

def mostrar_Pedidos():
    if len(detalle_Compras[0]) == 0:
        print("No hay pedidos registrado")
        return
    else:
        print("Lista de pedidos")
        for columna in range(len(detalle_Compras[0])):
            mostrar(columna)

def mostrar_Detalle_Pedido():
    if len(detalle_Compras[0]) == 0:
        print("No hay pedidos registrados")
        return
    else:
        codigo = int(input("Ingrese el código del pedido: "))
        if codigo in detalle_Compras[4]:
            codigoIndex = detalle_Compras[4].index(codigo)
            mostrar(codigoIndex)
            pago_QR_Pichincha(codigoIndex)
            return
        else:
            print("El codigo ingresado no existe.")
            return

def eliminar_Pedido():
    codigo = int(input("Ingrese el código del pedido: "))
    if codigo in detalle_Compras[4]:
        codigoIndex = detalle_Compras[4].index(codigo)
        for f in range(len(detalle_Compras[0])):
            detalle_Compras[f].pop(codigoIndex)
        print("Pedido eliminado con exito")
        return
    else:
        print("El código ingresado no existe")
        return

def pago_QR_Pichincha(i):
    texto_Pago = f"Datos del pago\n * Código del pedido: {detalle_Compras[4][i]}\n * Pago final: $ {detalle_Compras[5][i]}"
    codigo_QR = pyqrcode.create(texto_Pago)
    nombre_Archivo = f"CodigoQR.png"
    codigo_QR.png(nombre_Archivo, scale=8)
    print("Código QR generado exitosamente")

def main():
    print("Bienvenido a TECHWORLD")
    opcion = menu_Opciones()
    while opcion !=5:
        if opcion == 1:
            ingresar_Pedido()
        elif opcion == 2:
            mostrar_Pedidos()
        elif opcion == 3:
            mostrar_Detalle_Pedido()
        elif opcion == 4:
            eliminar_Pedido()
        opcion = menu_Opciones()
    print("Gracias por usar el sistema.")

main()