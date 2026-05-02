# Proyecto final integrador

productos = [
                ["Cepilo Dental" , "Higiene", 50 ,1200],    
                ["Labial" , "Estética", 20 ,7000],
                ["Shampoo" , "Higiene", 15 , 2000]
            ]

def agregar_producto():
    print("\nAlta de Producto\n")
       
    # Agregar un producto
    nombre = input("Ingrese el nombre del producto: ").strip()        
    categoria = input("Ingrese la categoría del producto: ").strip()
   
    cantidad = input("Ingrese las cantidades del producto que estaran disponibles: ").strip()
    precio = input("Ingrese el precio del producto: ").strip()
   
    if nombre == "" or categoria == "" or precio == "" or cantidad == "":
        print("Ningún campo puede estar vacío")
    else:
        try:
            cantidad = int(cantidad)
            precio = int(precio)
           
            productos.append([nombre, categoria, cantidad, precio])
        except ValueError:
            print("La cantidad y/o precio deben ser valores numéricos")
       
def listar_productos():        
    print("\nListado de productos\n")  
   
    for i in range(0,len(productos),1):
        print("Número de producto:", i)
        print("Nombre del producto:", productos[i][0])
        print("Categoria:", productos[i][1])
        print("Cantidad: ", productos[i][2])
        print("Precio:", productos[i][3])
        print("")        


def actualizar_stock():
    print("\nActualización de Stock\n")
   
    listar_productos()
   
    indice = int(input("Ingrese el número de producto cuyo stock desea actualizar: "))
   
    nueva_cantidad = int(input("Ingrese la nueva cantidad de stock disponible: "))
   
    productos[indice][2] = productos[indice][2]  + nueva_cantidad


def buscar_producto():
    print("\nBúsqueda de un Producto\n")
   
    producto_buscado = input("Ingrese el nombre del producto que desea consultar: ").strip()
           
    for producto in productos:    
        if producto_buscado.lower() in producto[0].lower():
            print("Nombre del producto:", producto[0])
            print("Categoria:", producto[1])
            print("Cantidad stock:", producto[2])
            print("Precio:", producto[3])
           
            break
    else:
        print("\nEl producto buscado no está en la lista\n")
   

def eliminar_producto():
    print("\nBaja de Producto\n")
   
    listar_productos()

    indice = int(input("Ingrese el número de producto que desea eliminar"))

    if indice >= 0 and indice < len(productos):
        productos.pop(indice)
        print("El producto ha sido eliminado")
    else:  
        print("Producto inexistente")  


def reporte_bajo_stock():
    print("\nReporte Bajo Stock\n")    
   
    minimo_stock = int(input("Ingrese la cantidad de stock mínimo esperada: "))
   
    hay_minimo = False
   
    for i in range(0,len(productos),1):
       
        if productos[i][2] <= minimo_stock:
       
            print(f"Id: {i} - Nombre: {productos[i][0]} - {productos[i][2]} unidades")
            hay_minimo = True
           
    if hay_minimo == False:
        print("No hay productos con bajo stock")          

   

def menu_principal():
    print("\nSistema de Gestión Básica De Productos\n")

    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Actualizar stock")
    print("4. Buscar producto")
    print("5. Eliminar producto")
    print("6. Reporte de bajo stock")
    print("7. Salir\n")



### Programa Principal ###

menu_principal()
opcion = int(input("Ingrese una opción: "))

while opcion != 7:
    if opcion == 1:
        agregar_producto()
    elif opcion == 2:
        listar_productos()
    elif opcion == 3:    
        actualizar_stock()
    elif opcion == 4:
        buscar_producto()
    elif opcion == 5:
        eliminar_producto()
    elif opcion == 6:
        reporte_bajo_stock()
    else:
        print("Ingresó una opción incorrecta")          
       
    menu_principal()

    opcion = int(input("Ingrese la opción deseada: "))

print("Gracias por usar Nuestro sistema de control y gestión de productos")