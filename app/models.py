from app.database import get_connection

def criar_talhao(nome, area_hectares, cultura, latitude=None, longitude=None):
    conn = get_connection()
    conn.execute(
        "INSERT INTO talhoes (nome, area_hectares, cultura, latitude, longitude) VALUES (?, ?, ?, ?, ?)",
        (nome, area_hectares, cultura, latitude, longitude)
    )
    conn.commit()
    conn.close()

def registrar_evento(talhao_id, tipo, data, descricao=""):
    conn = get_connection()
    conn.execute(
        "INSERT INTO eventos (talhao_id, tipo, data, descricao) VALUES (?, ?, ?, ?)",
        (talhao_id, tipo, data, descricao)
    )
    conn.commit()
    conn.close()

def registrar_colheita(talhao_id, data, quantidade_kg):
    conn = get_connection()
    conn.execute(
        "INSERT INTO colheitas (talhao_id, data, quantidade_kg) VALUES (?, ?, ?)",
        (talhao_id, data, quantidade_kg)
    )
    conn.commit()
    conn.close()

def listar_talhoes():
    conn = get_connection()
    talhoes = conn.execute("SELECT * FROM talhoes").fetchall()
    conn.close()
    return talhoes