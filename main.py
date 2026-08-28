from app.database import criar_tabelas
from app.models import criar_talhao, registrar_evento, registrar_colheita, listar_talhoes
from app.relatorios import produtividade_por_talhao, talhoes_sem_insumo
from app.clima import clima_por_talhao, avaliar_risco_climatico

def popular_dados_exemplo():
    """Só insere os dados de exemplo se o banco ainda estiver vazio."""
    talhoes_existentes = listar_talhoes()
    if len(talhoes_existentes) > 0:
        print("Banco já tem dados, pulando inserção de exemplo.\n")
        return

    criar_talhao("Talhão 1", 12.5, "Soja", latitude=-22.66, longitude=-50.38)
    registrar_evento(1, "plantio", "2026-09-01")
    registrar_evento(1, "insumo", "2026-09-15", "Adubação NPK")
    registrar_colheita(1, "2026-12-20", 45000)
    print("Dados de exemplo inseridos.\n")

def exibir_clima_dos_talhoes():
    """Busca e imprime o clima atual de cada talhão que tenha coordenadas cadastradas."""
    for talhao in listar_talhoes():
        clima = clima_por_talhao(talhao)

        if clima is None:
            print(f"{talhao['nome']}: sem coordenadas cadastradas ou clima indisponível.")
            continue

        print(
            f"{talhao['nome']}: {clima['temperatura_c']}°C, "
            f"chuva {clima['precipitacao_mm']}mm, "
            f"vento {clima['vento_kmh']}km/h, "
            f"umidade {clima['umidade_pct']}%"
        )

        alertas = avaliar_risco_climatico(clima)
        for alerta in alertas:
            print(f"  ⚠ {alerta}")

def main():
    criar_tabelas()
    popular_dados_exemplo()

    print("=== Produtividade ===")
    for linha in produtividade_por_talhao():
        print(dict(linha))

    print("\n=== Alertas de insumo ===")
    for linha in talhoes_sem_insumo(dias=15):
        print(dict(linha))

    print("\n=== Clima atual ===")
    exibir_clima_dos_talhoes()

if __name__ == "__main__":
    main()
