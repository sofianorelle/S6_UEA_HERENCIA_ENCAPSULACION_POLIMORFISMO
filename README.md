# 🍜 Bite Me Restaurant

Proyecto práctico de Python para la Semana 6 de Programación Orientada a Objetos. El sistema gestiona los **platillos** y **bebidas** de un restaurante de comida coreana aplicando los principios fundamentales de la POO. Implementa **herencia** a través de una clase padre, **encapsulación** con validación de datos para cuidar la información interna, y **polimorfismo** mediante la sobrescritura de métodos, todo bajo una estructura modular.

**Estudiante:** Sofia Norelle Borja Heras

---

# 📖 Descripción del sistema

**Bite Me Restaurant** es una aplicación desarrollada en Python que permite gestionar los productos de un restaurante. El sistema registra platillos y bebidas, organizándolos mediante una clase de servicio encargada de almacenar y mostrar toda la información del menú.

El proyecto fue desarrollado con el propósito de demostrar la correcta aplicación de los principios de la Programación Orientada a Objetos, manteniendo una estructura modular que facilita la organización, reutilización y mantenimiento del código.

---

# 📂 Estructura del proyecto

```text
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   ├── platillo.py
│   │   └── bebida.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Descripción de la estructura

**📁 modelos/**

Contiene las clases que representan las entidades principales del sistema.

- **producto.py:** Define la clase padre `Producto`, que contiene los atributos comunes de todos los productos.
- **platillo.py:** Define la clase `Platillo`, que hereda de `Producto` y agrega características propias de los alimentos.
- **bebida.py:** Define la clase `Bebida`, que hereda de `Producto` e incorpora atributos específicos de las bebidas.

**📁 servicios/**

Contiene la clase `Restaurante`, encargada de administrar la lista de productos registrados y mostrar el menú completo.

**📄 main.py**

Es el punto de entrada del programa. En este archivo se crean los objetos, se agregan al restaurante y se ejecuta la aplicación.

**📄 README.md**

Documento que describe el funcionamiento del proyecto, su estructura y los principios de Programación Orientada a Objetos implementados.

---

# 🧩 Principios de Programación Orientada a Objetos aplicados

## 📌 Herencia

La clase **Producto** actúa como clase padre del sistema. A partir de ella heredan las clases **Platillo** y **Bebida**, reutilizando atributos comunes como:

- Nombre
- Precio
- Disponibilidad

Cada clase hija incorpora además atributos propios:

**Platillo**

- Tipo de platillo
- Tiempo de preparación

**Bebida**

- Tipo de bebida
- Volumen

La herencia permite reutilizar código, reducir duplicidad y mantener una estructura más organizada.

---

## 📌 Encapsulación

Para proteger la información del sistema, el atributo **`__precio`** fue declarado como privado dentro de la clase `Producto`.

Su acceso se realiza mediante los métodos:

- `obtener_precio()`
- `cambiar_precio()`

El método `cambiar_precio()` valida que el nuevo valor sea mayor que cero antes de modificar el precio, evitando datos incorrectos dentro del sistema.

---

## 📌 Polimorfismo

Las clases **Platillo** y **Bebida** sobrescriben el método:

```python
mostrar_informacion()
```

Cuando la clase `Restaurante` recorre la lista de productos, Python ejecuta automáticamente el método correspondiente según el tipo de objeto almacenado, mostrando una presentación diferente para cada producto sin necesidad de realizar validaciones adicionales.

---

# ▶️ Ejecución del programa

1. Abrir el proyecto en Visual Studio Code.
2. Acceder a la carpeta del proyecto.
3. Ejecutar el archivo principal:

```bash
python main.py
```

Al ejecutar el programa se mostrará en consola el menú completo de **Bite Me Restaurant**, incluyendo la información de cada platillo y bebida registrados.

---

# 💻 Tecnologías utilizadas

- Python
- Visual Studio Code
- Git
- GitHub
- Programación Orientada a Objetos
- Programación modular

---

# ✅ Conceptos implementados

- Clases y objetos
- Constructores (`__init__`)
- Herencia
- Encapsulación
- Métodos Getter y Setter
- Polimorfismo
- Sobrescritura de métodos
- Uso de `super()`
- Organización modular del proyecto

---

# 💡 Reflexión

La Programación Orientada a Objetos permite desarrollar aplicaciones más organizadas, reutilizables y fáciles de mantener. La división del proyecto en módulos independientes mejora la legibilidad del código y facilita futuras ampliaciones del sistema. Asimismo, la aplicación de la herencia, la encapsulación y el polimorfismo contribuye a crear programas más seguros, escalables y eficientes, fortaleciendo las buenas prácticas de desarrollo en Python.