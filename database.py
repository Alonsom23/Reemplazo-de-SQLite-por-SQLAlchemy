from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# --- Configuración de la Conexión a MariaDB ---
DATABASE_URL = "mysql+pymysql://abel-123:passwordALK@localhost:3306/biblioteca_db"

# Crea el "engine" de SQLAlchemy, que es la interfaz principal con la base de datos.
# echo=True mostrará las sentencias SQL generadas en la consola (útil para depurar).
engine = create_engine(DATABASE_URL, echo=True)

# Base declarativa para tus modelos. Todos tus modelos de SQLAlchemy heredarán de ella.
Base = declarative_base()

# --- Definición del Modelo de Datos (Tabla 'libros') ---
class Book(Base):
    __tablename__ = 'libros' # Nombre de la tabla en la base de datos

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(255), nullable=False) # String(255) para limitar la longitud
    autor = Column(String(255), nullable=False)
    genero = Column(String(100), nullable=True) # nullable=True permite valores nulos
    leido = Column(Boolean, default=False, nullable=False) # Boolean se mapea a TINYINT(1) en MariaDB

    def __repr__(self):
        # Representación legible del objeto Book
        return f"<Book(id={self.id}, titulo='{self.titulo}', autor='{self.autor}', leido={self.leido})>"

# --- Función para Inicializar la Base de Datos (Crear Tablas) ---
def init_db():
    """Crea las tablas en la base de datos si no existen."""
    try:
        Base.metadata.create_all(engine)
        print("Tablas de la base de datos verificadas/creadas correctamente en MariaDB.")
    except Exception as e:
        print(f"Error al conectar o crear tablas en MariaDB: {e}")
        print("Asegúrate de que MariaDB esté corriendo, la base de datos exista y las credenciales sean correctas.")

# --- Configuración de Sesiones para Operaciones CRUD ---
# Cada sesión es una "conversación" con la base de datos.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Función de utilidad para obtener una sesión de base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

if __name__ == "__main__":
    init_db() # Si ejecutas database.py directamente, inicializa la DB