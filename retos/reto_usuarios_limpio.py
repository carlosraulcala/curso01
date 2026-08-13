import logging

# Configuración básica de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)
logger: logging.Logger = logging.getLogger(__name__)


def validar_usuario(email: str, edad: int) -> bool:
    """
    Valida las reglas de negocio del usuario:
    - El email debe incluir '@'.
    - El usuario debe ser mayor o igual a 18 años.
    """
    if "@" not in email:
        logger.warning("Email inválido.")
        return False

    if edad < 18:
        logger.warning("Es menor.")
        return False

    return True


def guardar_user(nombre: str, email: str, edad: int) -> bool:
    """
    Guarda el usuario si la validación es exitosa.
    Maneja excepciones como TypeError si se proporcionan tipos incompatibles.
    """
    logger.info("Guardando usuario...")

    try:
        if not validar_usuario(email, edad):
            return False

        logger.info("Usuario guardado exitosamente")
        return True

    except TypeError as err:
        logger.error(f"Error de tipo al procesar la edad ('{edad}'): {err}")
        return False
    except Exception as err:
        logger.error(f"Error inesperado al guardar el usuario: {err}")
        return False


if __name__ == "__main__":
    # Provocará un TypeError porque 'veinte' es texto y no se puede evaluar en edad < 18.
    # El error es capturado y registrado por logging en lugar de causar un Crash.
    guardar_user("Ana", "ana@mail.com", "veinte")  # type: ignore
 