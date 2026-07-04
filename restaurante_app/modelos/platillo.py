from modelos.producto import Producto

class Platillo(Producto):
    """
    Clase hija que hereda de Producto y añade atributos propios de comida.
    """
    def __init__(self, nombre, precio, tipo_platillo, tiempo_preparacion, disponibilidad=True):

        # Usamos super() para mandar los datos comunes al constructor del padre
        super().__init__(nombre, precio, disponibilidad)
        self.tipo_platillo = tipo_platillo
        self.tiempo_preparacion = tiempo_preparacion

    # Sobrescribimos el método para demostrar Polimorfismo
    def mostrar_informacion(self):
        print("\n🍜 [ PLATILLO REGISTRADO ]")
        print("—" * 35)
        
        # Reutilizamos la impresión de la clase padre
        super().mostrar_informacion()
        print(f"   🍱 Tipo:   {self.tipo_platillo}")
        print(f"   ⏱️ Tiempo: {self.tiempo_preparacion}")
        print("—" * 35)