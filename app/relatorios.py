from app.database import get_connection

def produtividade_por_talhao():
    conn = get_connection()
    query = """
        SELECT
            t.nome,
            t.cultura,
            t.area_hectares,
            SUM(c.quantidade_kg) AS total_colhido_kg,
            ROUND(SUM(c.quantidade_kg) / t.area_hectares, 2) AS kg_por_hectare
        FROM talhoes t
        JOIN colheitas c ON c.talhao_id = t.id
        GROUP BY t.id
        ORDER BY kg_por_hectare DESC
    """
    resultado = conn.execute(query).fetchall()
    conn.close()
    return resultado

def talhoes_sem_insumo(dias=15):
    """Alerta: talhões sem aplicação de insumo há mais de X dias"""
    conn = get_connection()
    query = """
        SELECT
            t.nome,
            MAX(e.data) AS ultima_aplicacao
        FROM talhoes t
        LEFT JOIN eventos e ON e.talhao_id = t.id AND e.tipo = 'insumo'
        GROUP BY t.id
        HAVING julianday('now') - julianday(ultima_aplicacao) > ?
           OR ultima_aplicacao IS NULL
    """
    return conn.execute(query, (dias,)).fetchall()