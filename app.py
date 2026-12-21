"""Exemplo seguro de login com sqlite3 usando consulta parametrizada e hash de senha."""

import getpass
import hashlib
import hmac
import secrets
import sqlite3

SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = secrets.token_bytes(16)
    senha_hash = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
    )
    return salt, senha_hash


def criar_banco() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            salt BLOB NOT NULL,
            senha_hash BLOB NOT NULL
        )
        """
    )

    salt, senha_hash = gerar_hash_senha("senha123")
    cursor.execute(
        "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
        ("alice", salt, senha_hash),
    )
    conn.commit()
    return conn


def login_seguro(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    cursor = conn.cursor()
    # Consulta parametrizada: o banco trata 'usuario' estritamente como dado, nunca como comando SQL.
    cursor.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    )
    resultado = cursor.fetchone()
    if resultado is None:
        return False

    salt, hash_armazenado = resultado
    _, hash_calculado = gerar_hash_senha(senha, salt=salt)
    return hmac.compare_digest(hash_armazenado, hash_calculado)


def main() -> None:
    conn = criar_banco()
    try:
        usuario = input("Usuário: ").strip()
        senha = getpass.getpass("Senha: ")

        if login_seguro(conn, usuario, senha):
            print("Login realizado com sucesso!")
        else:
            # Mensagem genérica evita enumeração de usuários
            print("Usuário ou senha inválidos.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
