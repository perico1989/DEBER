class Libro:
    """
    Clase que representa un libro en el mundo real.
    """

    # Método constructor: Define los atributos de la clase
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo      # Atributo 1
        self.autor = autor        # Atributo 2
        self.paginas = paginas    # Atributo 3

    # Método 1: Muestra la información del libro
    def mostrar_datos(self):
        print("--- Información del Libro ---")
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Páginas: {self.paginas}")
        print("-----------------------------")

    # Método 2: Indica si el libro es largo o corto según sus páginas
    def verificar_extension(self):
        if self.paginas > 300:
            print(f"'{self.titulo}' es un libro extenso.")
        else:
            print(f"'{self.titulo}' es un libro de lectura rápida.")


# --- Creación y uso de objetos (Requisito: al menos 2 objetos) ---

# Creamos el primer objeto
print("Cargando libro 1...")
libro_1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)

# Utilizamos sus métodos
libro_1.mostrar_datos()
libro_1.verificar_extension()
print("\n")

# Creamos el segundo objeto
print("Cargando libro 2...")
libro_2 = Libro("El Principito", "Antoine de Saint-Exupéry", 96)

# Utilizamos sus métodos
libro_2.mostrar_datos()
libro_2.verificar_extension()