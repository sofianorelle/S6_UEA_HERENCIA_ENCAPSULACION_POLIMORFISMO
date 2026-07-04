from modelos.producto import Producto

class Bebida(Producto):
    """
    Clase hija que hereda de Producto y añade atributos específicos de bebidas.
    """
    def __init__(self, nombre, precio, tipo_bebida, volumen, disponibilidad=True):
        
        # Reutilizamos los atributos heredados de la clase Producto
        super().__init__(nombre, precio, disponibilidad)
        self.tipo_bebida = tipo_bebida
        self.volumen = volumen

    # Sobrescribimos el método para el comportamiento polimórfico
    def mostrar_informacion(self):
        print("\n🥤 [ BEBIDA REGISTRADA ]")
        print("—" * 35)

        # Llamamos al método del padre
        super().mostrar_informacion()
        print(f"   🥤 Tipo:   {self.tipo_bebida}")
        print(f"   🧪 Vol:    {self.volumen}")
        print("—" * 35)