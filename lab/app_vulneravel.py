import sqlite3

def autenticar_usuario(usuario: str, senha: str) -> bool:
    conexao = sqlite3.connect("usuarios_lab.db")
    cursor = conexao.cursor()

    # VULNERÁVEL: Concatenação direta de entrada do usuário na query SQL (SQL Injection)
    query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    print(f"[DEBUG LAB] Executando query: {query}")

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None

if __name__ == "__main__":
    # Simulação de entrada maliciosa em ambiente isolado
    user_input = "admin' OR '1'='1"
    pass_input = "qualquer_coisa"
    print("Login autorizado?", autenticar_usuario(user_input, pass_input))
