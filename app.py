from database import Book, SessionLocal, init_db
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import or_ # Necesario para la búsqueda por título O autor

# --- Funciones CRUD (Create, Read, Update, Delete) ---

def add_book(titulo: str, autor: str, genero: str = None, leido: bool = False):
    """Agrega un nuevo libro a la base de datos."""
    db = SessionLocal()
    try:
        new_book = Book(titulo=titulo, autor=autor, genero=genero, leido=leido)
        db.add(new_book) # Añade el objeto Book a la sesión
        db.commit()      # Guarda los cambios en la base de datos
        db.refresh(new_book) # Actualiza el objeto con el ID generado
        print(f"Libro '{new_book.titulo}' agregado correctamente con ID: {new_book.id}.")
    except SQLAlchemyError as e:
        db.rollback() # Si hay un error, deshace la transacción
        print(f"Error al agregar libro: {e}")
    finally:
        db.close() # Cierra la sesión

def list_books():
    """Muestra todos los libros registrados en la biblioteca."""
    db = SessionLocal()
    try:
        books = db.query(Book).all() # Obtiene todos los objetos Book
        if not books:
            print("No hay libros registrados en la biblioteca.")
            return

        print("\n--- Libros en la Biblioteca ---")
        print(f"{'ID':<4} {'Título':<30} {'Autor':<25} {'Género':<20} {'Leído':<8}")
        print("-" * 90)
        for book in books:
            leido_str = "Sí" if book.leido else "No"
            genero_str = book.genero if book.genero else "N/A"
            print(f"{book.id:<4} {book.titulo:<30} {book.autor:<25} {genero_str:<20} {leido_str:<8}")
    except SQLAlchemyError as e:
        print(f"Error al listar libros: {e}")
    finally:
        db.close()

def search_books(query: str):
    """Busca libros por título, autor o género."""
    db = SessionLocal()
    try:
        # Usamos `or_` para buscar en múltiples columnas
        books = db.query(Book).filter(
            or_(
                Book.titulo.ilike(f'%{query}%'), # ilike para búsqueda insensible a mayúsculas/minúsculas
                Book.autor.ilike(f'%{query}%'),
                Book.genero.ilike(f'%{query}%')
            )
        ).all()

        if not books:
            print(f"No se encontraron libros que coincidan con '{query}'.")
            return

        print(f"\n--- Resultados de búsqueda para '{query}' ---")
        print(f"{'ID':<4} {'Título':<30} {'Autor':<25} {'Género':<20} {'Leído':<8}")
        print("-" * 90)
        for book in books:
            leido_str = "Sí" if book.leido else "No"
            genero_str = book.genero if book.genero else "N/A"
            print(f"{book.id:<4} {book.titulo:<30} {book.autor:<25} {genero_str:<20} {leido_str:<8}")
    except SQLAlchemyError as e:
        print(f"Error al buscar libros: {e}")
    finally:
        db.close()

def update_book(book_id: int, new_titulo: str = None, new_autor: str = None, new_genero: str = None, new_leido: bool = None):
    """Actualiza la información de un libro existente por su ID."""
    db = SessionLocal()
    try:
        book = db.query(Book).get(book_id) # Busca el libro por ID

        if not book:
            print(f"No se encontró ningún libro con el ID {book_id}.")
            return False

        updated = False
        if new_titulo is not None and new_titulo != "":
            book.titulo = new_titulo
            updated = True
        if new_autor is not None and new_autor != "":
            book.autor = new_autor
            updated = True
        if new_genero is not None and new_genero != "":
            book.genero = new_genero
            updated = True
        if new_leido is not None: # El usuario puede ingresar 'sí' o 'no', que se convierte a True/False
            book.leido = new_leido
            updated = True

        if updated:
            db.commit() # Guarda los cambios
            db.refresh(book) # Refresca el objeto con los datos actualizados
            print(f"Libro con ID {book_id} actualizado correctamente.")
            return True
        else:
            print("No se proporcionaron nuevos valores para actualizar.")
            return False
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error al actualizar libro: {e}")
        return False
    finally:
        db.close()

def delete_book(book_id: int):
    """Elimina un libro de la base de datos por su ID."""
    db = SessionLocal()
    try:
        book = db.query(Book).get(book_id) # Busca el libro por ID

        if not book:
            print(f"No se encontró ningún libro con el ID {book_id} para eliminar.")
            return False

        db.delete(book) # Marca el objeto para eliminación
        db.commit()     # Ejecuta la eliminación
        print(f"Libro con ID {book_id} ('{book.titulo}') eliminado correctamente.")
        return True
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error al eliminar libro: {e}")
        return False
    finally:
        db.close()

# --- Menú Interactivo de la Aplicación ---
def main_menu():
    """Muestra el menú principal y maneja la interacción del usuario."""
    init_db() # Asegura que la tabla de libros exista al iniciar la app

    while True:
        print("\n--- Menú de Biblioteca Personal (MariaDB + SQLAlchemy) ---")
        print("1. Agregar nuevo libro")
        print("2. Listar todos los libros")
        print("3. Buscar libros por título, autor o género")
        print("4. Actualizar información de un libro")
        print("5. Eliminar libro")
        print("6. Salir")

        choice = input("Selecciona una opción: ").strip()

        if choice == '1':
            print("\n--- Agregar Nuevo Libro ---")
            titulo = input("Título: ").strip()
            autor = input("Autor: ").strip()
            genero = input("Género (opcional): ").strip()
            leido_input = input("¿Leído? (sí/no): ").strip().lower()
            leido = True if leido_input == 'sí' else False

            if not titulo or not autor:
                print("Error: El título y el autor son obligatorios.")
            else:
                add_book(titulo, autor, genero if genero else None, leido)

        elif choice == '2':
            list_books()

        elif choice == '3':
            print("\n--- Buscar Libros ---")
            query = input("Buscar por título, autor o género: ").strip()
            if not query:
                print("La consulta de búsqueda no puede estar vacía.")
            else:
                search_books(query)

        elif choice == '4':
            print("\n--- Actualizar Libro ---")
            try:
                book_id = int(input("Introduce el ID del libro a actualizar: ").strip())
                print("Deja en blanco los campos que no quieras actualizar.")
                new_titulo = input("Nuevo título (dejar en blanco para no cambiar): ").strip()
                new_autor = input("Nuevo autor (dejar en blanco para no cambiar): ").strip()
                new_genero = input("Nuevo género (dejar en blanco para no cambiar): ").strip()
                new_leido_input = input("¿Nuevo estado (leído: sí/no, dejar en blanco para no cambiar)?: ").strip().lower()

                new_titulo = new_titulo if new_titulo else None
                new_autor = new_autor if new_autor else None
                new_genero = new_genero if new_genero else None
                new_leido = None
                if new_leido_input == 'sí':
                    new_leido = True
                elif new_leido_input == 'no':
                    new_leido = False

                update_book(book_id, new_titulo, new_autor, new_genero, new_leido)
            except ValueError:
                print("Error: El ID del libro debe ser un número entero.")

        elif choice == '5':
            print("\n--- Eliminar Libro ---")
            try:
                book_id = int(input("Introduce el ID del libro a eliminar: ").strip())
                delete_book(book_id)
            except ValueError:
                print("Error: El ID del libro debe ser un número entero.")

        elif choice == '6':
            print("Saliendo de la aplicación. ¡Hasta pronto!")
            break

        else:
            print("Opción no válida. Por favor, intenta de nuevo.")

if __name__ == "__main__":
    main_menu()