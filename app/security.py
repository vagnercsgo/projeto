import secrets
import hashlib
import hmac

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