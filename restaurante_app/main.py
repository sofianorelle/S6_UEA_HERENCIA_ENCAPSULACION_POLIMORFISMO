from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def main():
    # Instanciamos el servicio principal del menú
    mi_restaurante = Restaurante()

    # Instanciamos los dos Platillos requeridos (Dejamos uno Agotado para probar la lógica)
    platillo1 = Platillo("Bibimbap", 8.50, "Plato fuerte", "20 minutos", True)
    platillo2 = Platillo("Tteokbokki", 6.75, "Snack", "15 minutos", False)

    # Instanciamos las dos Bebidas requeridas
    bebida1 = Bebida("Milkis", 2.75, "Gaseosa", "250 ml", True)
    bebida2 = Bebida("Té de Yuja", 3.00, "Té", "300 ml", True)

    # Agregamos los objetos creados a la lista de administración
    mi_restaurante.agregar_producto(platillo1)
    mi_restaurante.agregar_producto(platillo2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_producto(bebida2)

    # Ejecutamos el método que demuestra el polimorfismo imprimiendo todo
    mi_restaurante.mostrar_menu_completo()

if __name__ == "__main__":
    main()