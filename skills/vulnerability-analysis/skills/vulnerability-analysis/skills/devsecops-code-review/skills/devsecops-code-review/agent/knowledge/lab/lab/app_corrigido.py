import sqlite3

def autenticar_usuario(usuario: str, senha: str) -> bool:
    conexao = sqlite3.connect("usuarios_lab.db")
    cursor = conexao.cursor()

    # SEGURO: Uso de consulta parametrizada (Prepared Statement) mitigando SQL Injection
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))

    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None

if __name__ == "__main__":
    user_input = "admin' OR '1'='1"
    pass_input = "qualquer_coisa"
    print("Login autorizado?", autenticar_usuario(user_input, pass_input))
