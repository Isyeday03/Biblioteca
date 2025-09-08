"""
Sistema de Gestión de Biblioteca Digital
Autor: Asistente Claude
Descripción: Sistema completo para gestionar una biblioteca digital con libros, usuarios y préstamos
"""

from datetime import datetime
from typing import List, Dict, Set, Optional, Tuple


class Libro:
    """
    Clase que representa un libro en la biblioteca digital.

    Utiliza tuplas para almacenar información inmutable como autor y título.
    """

    def __init__(self, titulo: str, autor: str, categoria: str, isbn: str):
        """
        Inicializa un nuevo libro.

        Args:
            titulo (str): Título del libro
            autor (str): Autor del libro
            categoria (str): Categoría del libro
            isbn (str): ISBN único del libro
        """
        # Usamos tupla para datos inmutables (autor, título)
        self._info_basica: Tuple[str, str] = (autor, titulo)
        self.categoria = categoria
        self.isbn = isbn
        self.disponible = True  # Estado de disponibilidad

    @property
    def autor(self) -> str:
        """Retorna el autor del libro."""
        return self._info_basica[0]

    @property
    def titulo(self) -> str:
        """Retorna el título del libro."""
        return self._info_basica[1]

    def __str__(self) -> str:
        """Representación en string del libro."""
        estado = "Disponible" if self.disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} - Categoría: {self.categoria} - ISBN: {self.isbn} - Estado: {estado}"

    def __repr__(self) -> str:
        """Representación técnica del libro."""
        return f"Libro(titulo='{self.titulo}', autor='{self.autor}', categoria='{self.categoria}', isbn='{self.isbn}')"


class Usuario:
    """
    Clase que representa un usuario de la biblioteca.

    Mantiene una lista de libros prestados y información del usuario.
    """

    def __init__(self, nombre: str, id_usuario: str):
        """
        Inicializa un nuevo usuario.

        Args:
            nombre (str): Nombre del usuario
            id_usuario (str): ID único del usuario
        """
        self.nombre = nombre
        self.id_usuario = id_usuario
        # Lista para gestionar libros prestados
        self.libros_prestados: List[Libro] = []
        self.fecha_registro = datetime.now()

    def prestar_libro(self, libro: Libro) -> bool:
        """
        Añade un libro a la lista de libros prestados del usuario.

        Args:
            libro (Libro): Libro a prestar

        Returns:
            bool: True si se prestó exitosamente, False si ya lo tenía
        """
        if libro not in self.libros_prestados:
            self.libros_prestados.append(libro)
            return True
        return False

    def devolver_libro(self, libro: Libro) -> bool:
        """
        Remueve un libro de la lista de libros prestados del usuario.

        Args:
            libro (Libro): Libro a devolver

        Returns:
            bool: True si se devolvió exitosamente, False si no lo tenía
        """
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)
            return True
        return False

    def tiene_libro(self, libro: Libro) -> bool:
        """Verifica si el usuario tiene prestado un libro específico."""
        return libro in self.libros_prestados

    def cantidad_libros_prestados(self) -> int:
        """Retorna la cantidad de libros actualmente prestados."""
        return len(self.libros_prestados)

    def __str__(self) -> str:
        """Representación en string del usuario."""
        return f"Usuario: {self.nombre} (ID: {self.id_usuario}) - Libros prestados: {len(self.libros_prestados)}"

    def __repr__(self) -> str:
        """Representación técnica del usuario."""
        return f"Usuario(nombre='{self.nombre}', id_usuario='{self.id_usuario}')"


class Biblioteca:
    """
    Clase principal que gestiona la biblioteca digital.

    Utiliza diccionarios para almacenamiento eficiente de libros por ISBN
    y conjuntos para gestionar IDs únicos de usuarios.
    """

    def __init__(self, nombre_biblioteca: str = "Biblioteca Digital"):
        """
        Inicializa la biblioteca.

        Args:
            nombre_biblioteca (str): Nombre de la biblioteca
        """
        self.nombre = nombre_biblioteca
        # Diccionario para búsqueda eficiente por ISBN
        self.libros: Dict[str, Libro] = {}
        # Conjunto para IDs únicos de usuarios
        self.usuarios_ids: Set[str] = set()
        # Diccionario para acceso rápido a usuarios
        self.usuarios: Dict[str, Usuario] = {}
        # Estadísticas
        self.total_prestamos = 0

    # ========== GESTIÓN DE LIBROS ==========

    def anadir_libro(self, libro: Libro) -> bool:
        """
        Añade un nuevo libro a la biblioteca.

        Args:
            libro (Libro): Libro a añadir

        Returns:
            bool: True si se añadió exitosamente, False si ya existía
        """
        if libro.isbn not in self.libros:
            self.libros[libro.isbn] = libro
            print(f"✅ Libro añadido: {libro.titulo}")
            return True
        else:
            print(f"❌ El libro con ISBN {libro.isbn} ya existe en la biblioteca")
            return False

    def quitar_libro(self, isbn: str) -> bool:
        """
        Quita un libro de la biblioteca.

        Args:
            isbn (str): ISBN del libro a quitar

        Returns:
            bool: True si se quitó exitosamente, False si no existía o estaba prestado
        """
        if isbn in self.libros:
            libro = self.libros[isbn]
            if libro.disponible:
                titulo = libro.titulo
                del self.libros[isbn]
                print(f"✅ Libro eliminado: {titulo}")
                return True
            else:
                print(f"❌ No se puede eliminar '{libro.titulo}' porque está prestado")
                return False
        else:
            print(f"❌ No se encontró libro con ISBN: {isbn}")
            return False

    # ========== GESTIÓN DE USUARIOS ==========

    def registrar_usuario(self, usuario: Usuario) -> bool:
        """
        Registra un nuevo usuario en la biblioteca.

        Args:
            usuario (Usuario): Usuario a registrar

        Returns:
            bool: True si se registró exitosamente, False si ya existía
        """
        if usuario.id_usuario not in self.usuarios_ids:
            self.usuarios_ids.add(usuario.id_usuario)
            self.usuarios[usuario.id_usuario] = usuario
            print(f"✅ Usuario registrado: {usuario.nombre} (ID: {usuario.id_usuario})")
            return True
        else:
            print(f"❌ El usuario con ID {usuario.id_usuario} ya está registrado")
            return False

    def dar_baja_usuario(self, id_usuario: str) -> bool:
        """
        Da de baja a un usuario de la biblioteca.

        Args:
            id_usuario (str): ID del usuario a dar de baja

        Returns:
            bool: True si se dio de baja exitosamente, False si no existía o tiene libros prestados
        """
        if id_usuario in self.usuarios_ids:
            usuario = self.usuarios[id_usuario]
            if len(usuario.libros_prestados) == 0:
                nombre = usuario.nombre
                self.usuarios_ids.remove(id_usuario)
                del self.usuarios[id_usuario]
                print(f"✅ Usuario dado de baja: {nombre}")
                return True
            else:
                print(
                    f"❌ No se puede dar de baja a {usuario.nombre} porque tiene {len(usuario.libros_prestados)} libros prestados")
                return False
        else:
            print(f"❌ No se encontró usuario con ID: {id_usuario}")
            return False

    # ========== GESTIÓN DE PRÉSTAMOS ==========

    def prestar_libro(self, isbn: str, id_usuario: str) -> bool:
        """
        Presta un libro a un usuario.

        Args:
            isbn (str): ISBN del libro a prestar
            id_usuario (str): ID del usuario que solicita el préstamo

        Returns:
            bool: True si se prestó exitosamente, False en caso contrario
        """
        # Verificar que exista el libro
        if isbn not in self.libros:
            print(f"❌ No se encontró libro con ISBN: {isbn}")
            return False

        # Verificar que exista el usuario
        if id_usuario not in self.usuarios_ids:
            print(f"❌ No se encontró usuario con ID: {id_usuario}")
            return False

        libro = self.libros[isbn]
        usuario = self.usuarios[id_usuario]

        # Verificar disponibilidad del libro
        if not libro.disponible:
            print(f"❌ El libro '{libro.titulo}' no está disponible")
            return False

        # Realizar el préstamo
        libro.disponible = False
        usuario.prestar_libro(libro)
        self.total_prestamos += 1

        print(f"✅ Libro '{libro.titulo}' prestado a {usuario.nombre}")
        return True

    def devolver_libro(self, isbn: str, id_usuario: str) -> bool:
        """
        Procesa la devolución de un libro.

        Args:
            isbn (str): ISBN del libro a devolver
            id_usuario (str): ID del usuario que devuelve el libro

        Returns:
            bool: True si se devolvió exitosamente, False en caso contrario
        """
        # Verificar que exista el libro
        if isbn not in self.libros:
            print(f"❌ No se encontró libro con ISBN: {isbn}")
            return False

        # Verificar que exista el usuario
        if id_usuario not in self.usuarios_ids:
            print(f"❌ No se encontró usuario con ID: {id_usuario}")
            return False

        libro = self.libros[isbn]
        usuario = self.usuarios[id_usuario]

        # Verificar que el usuario tenga el libro
        if not usuario.tiene_libro(libro):
            print(f"❌ El usuario {usuario.nombre} no tiene prestado el libro '{libro.titulo}'")
            return False

        # Realizar la devolución
        libro.disponible = True
        usuario.devolver_libro(libro)

        print(f"✅ Libro '{libro.titulo}' devuelto por {usuario.nombre}")
        return True

    # ========== BÚSQUEDAS ==========

    def buscar_por_titulo(self, titulo: str) -> List[Libro]:
        """
        Busca libros por título (búsqueda parcial, no sensible a mayúsculas).

        Args:
            titulo (str): Título o parte del título a buscar

        Returns:
            List[Libro]: Lista de libros que coinciden con el título
        """
        resultados = []
        titulo_lower = titulo.lower()

        for libro in self.libros.values():
            if titulo_lower in libro.titulo.lower():
                resultados.append(libro)

        return resultados

    def buscar_por_autor(self, autor: str) -> List[Libro]:
        """
        Busca libros por autor (búsqueda parcial, no sensible a mayúsculas).

        Args:
            autor (str): Autor o parte del nombre del autor a buscar

        Returns:
            List[Libro]: Lista de libros que coinciden con el autor
        """
        resultados = []
        autor_lower = autor.lower()

        for libro in self.libros.values():
            if autor_lower in libro.autor.lower():
                resultados.append(libro)

        return resultados

    def buscar_por_categoria(self, categoria: str) -> List[Libro]:
        """
        Busca libros por categoría (búsqueda exacta, no sensible a mayúsculas).

        Args:
            categoria (str): Categoría a buscar

        Returns:
            List[Libro]: Lista de libros de la categoría especificada
        """
        resultados = []
        categoria_lower = categoria.lower()

        for libro in self.libros.values():
            if libro.categoria.lower() == categoria_lower:
                resultados.append(libro)

        return resultados

    def buscar_por_isbn(self, isbn: str) -> Optional[Libro]:
        """
        Busca un libro específico por su ISBN.

        Args:
            isbn (str): ISBN del libro a buscar

        Returns:
            Optional[Libro]: El libro si existe, None si no existe
        """
        return self.libros.get(isbn)

    # ========== LISTADOS Y REPORTES ==========

    def listar_libros_prestados(self, id_usuario: str) -> List[Libro]:
        """
        Lista todos los libros prestados a un usuario específico.

        Args:
            id_usuario (str): ID del usuario

        Returns:
            List[Libro]: Lista de libros prestados al usuario
        """
        if id_usuario in self.usuarios_ids:
            return self.usuarios[id_usuario].libros_prestados.copy()
        return []

    def listar_todos_los_libros(self) -> List[Libro]:
        """Retorna una lista de todos los libros en la biblioteca."""
        return list(self.libros.values())

    def listar_libros_disponibles(self) -> List[Libro]:
        """Retorna una lista de todos los libros disponibles."""
        return [libro for libro in self.libros.values() if libro.disponible]

    def listar_libros_no_disponibles(self) -> List[Libro]:
        """Retorna una lista de todos los libros actualmente prestados."""
        return [libro for libro in self.libros.values() if not libro.disponible]

    def listar_usuarios(self) -> List[Usuario]:
        """Retorna una lista de todos los usuarios registrados."""
        return list(self.usuarios.values())

    def obtener_estadisticas(self) -> Dict[str, any]:
        """
        Retorna estadísticas generales de la biblioteca.

        Returns:
            Dict: Diccionario con estadísticas
        """
        total_libros = len(self.libros)
        libros_disponibles = len(self.listar_libros_disponibles())
        libros_prestados = total_libros - libros_disponibles
        total_usuarios = len(self.usuarios)

        return {
            "nombre_biblioteca": self.nombre,
            "total_libros": total_libros,
            "libros_disponibles": libros_disponibles,
            "libros_prestados": libros_prestados,
            "total_usuarios": total_usuarios,
            "total_prestamos_realizados": self.total_prestamos
        }

    def imprimir_estadisticas(self):
        """Imprime las estadísticas de la biblioteca de forma legible."""
        stats = self.obtener_estadisticas()
        print(f"\n📊 ESTADÍSTICAS DE {stats['nombre_biblioteca'].upper()}")
        print("=" * 50)
        print(f"📚 Total de libros: {stats['total_libros']}")
        print(f"✅ Libros disponibles: {stats['libros_disponibles']}")
        print(f"📖 Libros prestados: {stats['libros_prestados']}")
        print(f"👥 Total de usuarios: {stats['total_usuarios']}")
        print(f"🔄 Total de préstamos realizados: {stats['total_prestamos_realizados']}")
        print("=" * 50)


def main():
    """
    Función principal para probar el sistema de biblioteca digital.
    Incluye ejemplos de uso de todas las funcionalidades.
    """
    print("🏛️ SISTEMA DE GESTIÓN DE BIBLIOTECA DIGITAL")
    print("=" * 60)

    # Crear instancia de biblioteca
    biblioteca = Biblioteca("Biblioteca Central PyCharm")

    print("\n1️⃣ CREANDO Y AÑADIENDO LIBROS...")
    print("-" * 40)

    # Crear algunos libros
    libros_ejemplo = [
        Libro("Cien años de soledad", "Gabriel García Márquez", "Ficción", "978-84-376-0494-7"),
        Libro("1984", "George Orwell", "Distopía", "978-0-452-28423-4"),
        Libro("El Quijote", "Miguel de Cervantes", "Clásico", "978-84-376-0495-4"),
        Libro("Python Programming", "John Smith", "Programación", "978-1-234-56789-0"),
        Libro("Clean Code", "Robert C. Martin", "Programación", "978-0-132-35088-4"),
        Libro("Sapiens", "Yuval Noah Harari", "Historia", "978-0-062-31609-6")
    ]

    # Añadir libros a la biblioteca
    for libro in libros_ejemplo:
        biblioteca.anadir_libro(libro)

    print("\n2️⃣ REGISTRANDO USUARIOS...")
    print("-" * 40)

    # Crear y registrar usuarios
    usuarios_ejemplo = [
        Usuario("Ana García", "USR001"),
        Usuario("Carlos Ruiz", "USR002"),
        Usuario("María López", "USR003"),
        Usuario("Juan Pérez", "USR004")
    ]

    for usuario in usuarios_ejemplo:
        biblioteca.registrar_usuario(usuario)

    print("\n3️⃣ REALIZANDO PRÉSTAMOS...")
    print("-" * 40)

    # Realizar algunos préstamos
    prestamos = [
        ("978-84-376-0494-7", "USR001"),  # Cien años de soledad a Ana
        ("978-0-452-28423-4", "USR002"),  # 1984 a Carlos
        ("978-1-234-56789-0", "USR001"),  # Python Programming a Ana
        ("978-0-132-35088-4", "USR003")  # Clean Code a María
    ]

    for isbn, id_usuario in prestamos:
        biblioteca.prestar_libro(isbn, id_usuario)

    print("\n4️⃣ BÚSQUEDAS EN EL CATÁLOGO...")
    print("-" * 40)

    # Búsqueda por título
    print("🔍 Búsqueda por título 'Python':")
    resultados = biblioteca.buscar_por_titulo("Python")
    for libro in resultados:
        print(f"  📖 {libro}")

    # Búsqueda por autor
    print("\n🔍 Búsqueda por autor 'García':")
    resultados = biblioteca.buscar_por_autor("García")
    for libro in resultados:
        print(f"  📖 {libro}")

    # Búsqueda por categoría
    print("\n🔍 Búsqueda por categoría 'Programación':")
    resultados = biblioteca.buscar_por_categoria("Programación")
    for libro in resultados:
        print(f"  📖 {libro}")

    print("\n5️⃣ LISTANDO LIBROS PRESTADOS...")
    print("-" * 40)

    # Mostrar libros prestados por usuario
    for usuario in biblioteca.listar_usuarios():
        libros_prestados = biblioteca.listar_libros_prestados(usuario.id_usuario)
        print(f"👤 {usuario.nombre} tiene prestados {len(libros_prestados)} libros:")
        for libro in libros_prestados:
            print(f"  📚 {libro.titulo} - {libro.autor}")
        print()

    print("\n6️⃣ PROCESANDO DEVOLUCIONES...")
    print("-" * 40)

    # Devolver algunos libros
    biblioteca.devolver_libro("978-0-452-28423-4", "USR002")  # Carlos devuelve 1984
    biblioteca.devolver_libro("978-1-234-56789-0", "USR001")  # Ana devuelve Python Programming

    print("\n7️⃣ ESTADÍSTICAS FINALES...")
    print("-" * 40)
    biblioteca.imprimir_estadisticas()

    print("\n8️⃣ ESTADO FINAL DE LIBROS...")
    print("-" * 40)
    print("📚 LIBROS DISPONIBLES:")
    for libro in biblioteca.listar_libros_disponibles():
        print(f"  ✅ {libro}")

    print("\n📚 LIBROS PRESTADOS:")
    for libro in biblioteca.listar_libros_no_disponibles():
        print(f"  🔒 {libro}")

    print("\n9️⃣ INTENTOS DE OPERACIONES INVÁLIDAS...")
    print("-" * 40)

    # Probar operaciones que deberían fallar
    print("Intentando prestar un libro ya prestado:")
    biblioteca.prestar_libro("978-84-376-0494-7", "USR004")  # Ya prestado a Ana

    print("\nIntentando dar de baja un usuario con libros prestados:")
    biblioteca.dar_baja_usuario("USR001")  # Ana tiene libros prestados

    print("\nIntentando eliminar un libro prestado:")
    biblioteca.quitar_libro("978-84-376-0494-7")  # Prestado a Ana

    print("\n🎉 DEMOSTRACIÓN COMPLETADA")
    print("=" * 60)


if __name__ == "__main__":
    main()