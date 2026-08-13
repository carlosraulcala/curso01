import os
import logging
from typing import Optional

# Configuración básica del registrador de logs
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)
logger: logging.Logger = logging.getLogger(__name__)

# Constantes del dominio
MONTO_MAXIMO_PERMITIDO: float = 1000.0


class ErrorPago(Exception):
    """Excepción personalizada para errores en el procesamiento del pago."""
    pass


class ErrorBaseDatos(Exception):
    """Excepción personalizada para errores en la conexión o datos de la BD."""
    pass


def cargar_variables_entorno(ruta_env: str = ".env") -> None:
    """Carga variables desde un archivo .env si no están presentes en os.environ."""
    if os.path.exists(ruta_env):
        try:
            with open(ruta_env, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if linea and not linea.startswith("#") and "=" in linea:
                        clave, valor = linea.split("=", 1)
                        os.environ.setdefault(clave.strip(), valor.strip())
        except Exception as err:
            logger.warning(f"No se pudo cargar el archivo {ruta_env}: {err}")


def validar_monto(monto: float) -> bool:
    """Valida el monto según las reglas de negocio."""
    if monto <= 0:
        logger.warning(f"Monto inválido: {monto}. Debe ser mayor a 0.")
        return False
    if monto > MONTO_MAXIMO_PERMITIDO:
        logger.warning(f"Monto muy alto: {monto}")
        return False
    return True


def conectar_db() -> str:
    """Conecta a la base de datos obteniendo usuario y contraseña de entorno."""
    db_user: str = os.getenv("DB_USER", "admin")
    db_pass: Optional[str] = os.getenv("DB_PASSWORD")

    if not db_pass:
        logger.error("Credenciales incompletas: No se encontró DB_PASSWORD.")
        raise ErrorBaseDatos("DB_PASSWORD no configurada en las variables de entorno.")

    logger.info(f"Conectado a db con {db_user}")
    return db_user


def cobrar_tarjeta(usuario: str) -> None:
    """Simula el cobro a la tarjeta del usuario."""
    try:
        logger.info(f"Cobrando tarjeta de {usuario}")
    except Exception as err:
        logger.error(f"Error al cobrar a {usuario}: {err}")
        raise ErrorPago(f"Fallo en el procesamiento de tarjeta para {usuario}.") from err


def enviar_correo_notificacion(usuario: str, monto: float) -> None:
    """Simula el envío de un correo de notificación al usuario."""
    try:
        logger.info(f"Enviando correo a {usuario} sobre pago de {monto}")
    except Exception as err:
        logger.error(f"Error al enviar correo a {usuario}: {err}")


def hacer_transaccion(monto: float, usuario: str, password: str) -> bool:
    """
    Orquesta la transacción de pago aplicando el Principio de Responsabilidad Única (SRP).
    """
    logger.info(f"iniciando el pago de {monto}")

    try:
        # 1. Cargar variables de entorno si existen
        cargar_variables_entorno()

        # 2. Validación de regla de negocio
        if not validar_monto(monto):
            return False

        # 3. Conexión a Base de Datos
        conectar_db()

        # 4. Cobro de tarjeta
        cobrar_tarjeta(usuario)

        # 5. Envío de notificación
        enviar_correo_notificacion(usuario, monto)

        return True

    except (ErrorBaseDatos, ErrorPago) as err:
        logger.error(f"Transacción abortada debido a un error: {err}")
        return False
    except Exception as err:
        logger.error(f"Error inesperado durante la transacción: {err}")
        return False


if __name__ == "__main__":
    # Bloque para probar la ejecución
    hacer_transaccion(500.0, "Juan", "123")