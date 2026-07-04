class Restaurante:
    """
    Clase de servicio encargada de administrar y listar los productos del menú.
    """
    def __init__(self):

        # Lista vacía donde se almacenarán todos los objetos de forma centralizada
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def mostrar_menu_completo(self):

        # Cabecera estética para la terminal
        print("\n" + "═" * 45)
        print("   🥢 ✨  BITE ME RESTAURANT - MENÚ  ✨ 🥢   ")
        print("═" * 45)
        
        if not self.productos:
            print(" ⚠️  El menú se encuentra vacío en este momento.")
            return

        # POLIMORFISMO:
        # Recorremos la lista única y Python ejecuta automáticamente el mostrar_informacion()
        # correspondiente a la clase de cada objeto (Platillo o Bebida)
        for producto in self.productos:
            producto.mostrar_informacion()
            
        print("\n" + "═" * 45)
        print("        ¡Buen provecho / 맛있게 드세요! 😋       ")
        print("═" * 45 + "\n")