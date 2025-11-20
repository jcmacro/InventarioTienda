class InventarioTienda:
    def __init__(self):
        self.inventario = {}    # Diccionario: producto -> cantidad
        self.agotados = set()   # Conjunto para productos agotados

    # Metodo para añadir productos al inventario
    def agregar_producto(self, producto, cantidad):
        if producto in self.inventario:
            self.inventario[producto] += cantidad
            print(f"➕ Se añadieron {cantidad} unidades a '{producto}'. Total: {self.inventario[producto]}")
        else:
            self.inventario[producto] = cantidad
            print(f"Producto '{producto}' agregado con {cantidad} unidades.")

    # Metodo para vender y actualizar stock
    def vender_producto(self, producto, cantidad):
        if producto not in self.inventario:
            print(f"El producto '{producto}' no existe en el inventario.")
            return

        if self.inventario[producto] <= 0:
            print(f"El producto '{producto}' ya está agotado.")
            self.agotados.add(producto)
            return

        if cantidad > self.inventario[producto]:
            print(f"️Stock insuficiente de '{producto}'. Disponible: {self.inventario[producto]}")
            return

        # Restar cantidad
        self.inventario[producto] -= cantidad
        print(f"Venta realizada: {cantidad} {producto}. Stock restante: {self.inventario[producto]}")

        # Marcar como agotado si llega a 0
        if self.inventario[producto] == 0:
            self.agotados.add(producto)
            print(f"El producto '{producto}' se ha agotado.")

    # Metodo para mostrar inventario y estado
    def mostrar_inventario(self):
        print("\n Inventario actualizado:")
        if not self.inventario:
            print("Inventario vacío.")
        else:
            for producto, cantidad in self.inventario.items():
                estado = "AGOTADO" if producto in self.agotados else "Disponible"
                print(f"- {producto}: {cantidad} ({estado})")

        print(f"\n Productos agotados: {self.agotados if self.agotados else 'Ninguno'}")


# Programa principal con menú
def main():
    tienda = InventarioTienda()

    while True:
        print("\n--- Sistema de Inventario ---")
        print("1. Agregar producto")
        print("2. Vender producto")
        print("3. Mostrar inventario")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            producto = input("Ingrese el nombre del producto: ")
            cantidad = int(input("Ingrese la cantidad: "))
            tienda.agregar_producto(producto, cantidad)
        elif opcion == "2":
            producto = input("Ingrese el nombre del producto: ")
            cantidad = int(input("Ingrese la cantidad a vender: "))
            tienda.vender_producto(producto, cantidad)
        elif opcion == "3":
            tienda.mostrar_inventario()
        elif opcion == "4":
            print(" Saliendo del sistema, gracias por preferirnos...")
            break
        else:
            print(" Opción no válida, intente de nuevo.")

if __name__ == "__main__": #retorno a menu principal
    main()
