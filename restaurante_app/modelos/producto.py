class Producto:
    """
    Clase padre para representar un producto general de Bite Me Restaurant.
    """
    def __init__(self, nombre, precio, disponibilidad=True):
        self.nombre = nombre

        # Aplicamos encapsulación protegiendo el precio con __
        self.__precio = precio
        self.disponibilidad = disponibilidad

    # Método Getter para poder leer el precio protegido desde fuera
    def obtener_precio(self):
        return self.__precio

    # Método Setter para modificar el precio con su validación obligatoria
    def cambiar_precio(self, nuevo_precio):

        # Validamos que el precio no sea negativo ni cero
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("❌ Error: El precio debe ser mayor que cero.")

    def mostrar_informacion(self):
        
        # Mostramos un emoji dinámico dependiendo del estado
        estado = "🟢 Disponible" if self.disponibilidad else "🔴 Agotado"
        print(f"   📌 Nombre: {self.nombre}")
        print(f"   💵 Precio: ${self.obtener_precio():.2f}")
        print(f"   🔄 Estado: {estado}")