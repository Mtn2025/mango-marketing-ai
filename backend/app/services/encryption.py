"""
Servicio de cifrado de API keys con Fernet (AES-128-CBC + HMAC-SHA256).

La clave se lee de la variable de entorno ENCRYPTION_KEY, que es obligatoria.
Genera una con:

    python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

Compatibilidad: versiones anteriores guardaban las API keys en texto plano.
Si un valor no es un token Fernet válido, se devuelve tal cual (con una
advertencia en el log) para no romper configuraciones existentes. Al volver
a guardar la configuración, la key queda cifrada.
"""

import logging
from typing import Optional

from cryptography.fernet import Fernet, InvalidToken

from app.core.config import settings

logger = logging.getLogger(__name__)


class EncryptionService:
    """
    Cifra y descifra API keys con la clave ENCRYPTION_KEY.
    """

    def __init__(self, key: str):
        try:
            self._cipher = Fernet(key.encode())
        except (ValueError, TypeError) as exc:
            raise RuntimeError(
                "ENCRYPTION_KEY no es una clave Fernet válida (32 bytes en base64 url-safe). "
                "Genera una con: python -c \"from cryptography.fernet import Fernet; "
                "print(Fernet.generate_key().decode())\""
            ) from exc

    def encrypt(self, text: Optional[str]) -> Optional[str]:
        """
        Cifra un texto. Devuelve None si el texto está vacío.
        """
        if not text:
            return None
        return self._cipher.encrypt(text.encode()).decode()

    def decrypt(self, encrypted_text: Optional[str]) -> Optional[str]:
        """
        Descifra un texto. Si no es un token válido, asume que es un valor
        antiguo guardado en texto plano y lo devuelve sin cambios.
        """
        if not encrypted_text:
            return None
        try:
            return self._cipher.decrypt(encrypted_text.encode()).decode()
        except InvalidToken:
            logger.warning(
                "API key guardada sin cifrar (valor de una versión anterior). "
                "Vuelve a guardar la configuración para cifrarla."
            )
            return encrypted_text

    @staticmethod
    def generate_key() -> str:
        """
        Genera una clave Fernet nueva.
        """
        return Fernet.generate_key().decode()


# Instancia global del servicio
encryption_service = EncryptionService(settings.ENCRYPTION_KEY)
