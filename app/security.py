import secrets
import hashlib
import hmac
import os
from datetime import datetime, timezone, timedelta
import jwt

SECRET_KEY = os.getenv("JWT_SECRET_KEY", "segredo-de-desenvolvimento-trocar-em-producao")
ALGORITMO = "HS256"
EXPIRACAO_MINUTOS = 60

def gerar_hash_senha(senha: str) -> str:
    iteracoes = 600_000
    salt = secrets.token_bytes(16)
    hash_bytes = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, iteracoes)
    return f"{iteracoes}${salt.hex()}${hash_bytes.hex()}"

def verificar_senha(senha: str, senha_hash: str) -> bool:
    try:
        iteracoes_str, salt_hex, hash_salvo_hex = senha_hash.split("$")
        iteracoes = int(iteracoes_str)
        salt = bytes.fromhex(salt_hex)
    except ValueError:
        return False

    hash_calculado = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, iteracoes)
    return hmac.compare_digest(hash_calculado.hex(), hash_salvo_hex)

def criar_token_acesso(usuario_id: int, tipo: str) -> str:
    payload = {
        "sub": str(usuario_id),
        "tipo": tipo,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=EXPIRACAO_MINUTOS)
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITMO)

def decodificar_token(token: str) -> dict | None:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITMO])
    except jwt.InvalidTokenError:
        return None