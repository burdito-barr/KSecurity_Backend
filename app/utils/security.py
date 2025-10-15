from werkzeug.security import generate_password_hash, check_password_hash
import secrets
import string

# Encriptar contraseña
def encriptar_password(password: str) -> str: # Devuelve el hash de la contraseña
    return generate_password_hash(password)

#  Verificar contraseña
def verify_password(password: str, password_hash: str) -> bool: # Compara la contraseña con el hash
    return check_password_hash(password_hash, password)

# Generar token aleatorio seguro
def generate_token(longitud: int = 32) -> str: # Devuelve un token aleatorio seguro
    caracteres = string.ascii_letters + string.digits
    return ''.join(secrets.choice(caracteres) for _ in range(longitud))

#  Validar si un string es seguro (opcional)

def its_security_password(password: str, min_length: int = 6) -> bool: # Verifica si la contraseña cumple con los requisitos mínimos
    if len(password) < min_length:
        return False
    if not any(c.isupper() for c in password):
        return False
    if not any(c.isdigit() for c in password):
        return False
    return True
