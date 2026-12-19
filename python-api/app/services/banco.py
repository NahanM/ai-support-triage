from datetime import datetime
import sqlite3

def abrir_banco(caminho: str):
    con = sqlite3.connect(caminho, check_same_thread=False)
    con.row_factory = sqlite3.Row
    
    con.execute("""CREATE TABLE IF NOT EXISTS chamado (id INTEGER PRIMARY KEY, titulo TEXT, prioridade TEXT, descricao TEXT, usuarios_afetados 
INTEGER, criado_em TEXT, categoria TEXT, tipo TEXT, sistema_parado BOOLEAN, possui_workaround BOOLEAN, score INTEGER)""")

    return con

def salvar_chamado(con, chamado, classificacao, score, prioridade):
    if classificacao is None:
        categoria = None
        tipo = None
        sistema_parado = None
    else: 
        categoria = classificacao.categoria.value
        tipo = classificacao.tipo.value
        sistema_parado = classificacao.sistema_parado
    
    criado_em = datetime.now().isoformat()
        
    cursor = con.execute("""INSERT INTO chamado (titulo, prioridade, descricao, usuarios_afetados, criado_em, categoria, 
                         tipo, sistema_parado, possui_workaround, score) 
                         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                         (chamado.titulo, prioridade, chamado.descricao, 
                         chamado.usuarios_afetados, criado_em, categoria, tipo, sistema_parado, 
                         chamado.possui_workaround, score))
    con.commit()
    
    return cursor.lastrowid

def buscar_chamado(con, id):
    linha = con.execute("SELECT * FROM chamado WHERE id = ?", (id,)).fetchone()
    
    if linha is None:
        return None
    
    return dict(linha)

    