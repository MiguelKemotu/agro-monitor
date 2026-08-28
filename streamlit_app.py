import streamlit as st

from app.database import criar_tabelas
from app.models import criar_talhao, listar_talhoes
from app.relatorios import produtividade_por_talhao, talhoes_sem_insumo
from app.clima import clima_por_talhao, avaliar_risco_climatico

st.set_page_config(page_title="Agro Monitor", page_icon="🌾", layout="wide")

# Garante que as tabelas existem toda vez que o app é iniciado
# (não faz nada se elas já existirem, graças ao IF NOT EXISTS)
criar_tabelas()

st.title("🌾 Agro Monitor")

aba_talhoes, aba_produtividade, aba_alertas, aba_clima, aba_cadastro = st.tabs(
    ["Talhões", "Produtividade", "Alertas de insumo", "Clima", "Cadastrar talhão"]
)

with aba_talhoes:
    talhoes = listar_talhoes()
    if talhoes:
        # st.dataframe aceita uma lista de dicionários direto, sem precisar de pandas
        st.dataframe([dict(t) for t in talhoes], use_container_width=True)
    else:
        st.info("Nenhum talhão cadastrado ainda.")

with aba_produtividade:
    dados = produtividade_por_talhao()
    if dados:
        st.dataframe([dict(d) for d in dados], use_container_width=True)
        st.bar_chart({linha["nome"]: linha["kg_por_hectare"] for linha in dados})
    else:
        st.info("Ainda não há colheitas registradas para calcular produtividade.")

with aba_alertas:
    dias = st.slider("Alertar se não houver insumo há mais de (dias):", 1, 60, 15)
    alertas = talhoes_sem_insumo(dias=dias)
    if alertas:
        for linha in alertas:
            ultima = linha["ultima_aplicacao"] or "nunca aplicado"
            st.warning(f"**{linha['nome']}** — última aplicação: {ultima}")
    else:
        st.success("Nenhum talhão em alerta no momento.")

with aba_clima:
    talhoes = listar_talhoes()
    if not talhoes:
        st.info("Cadastre um talhão com latitude/longitude para ver o clima.")
    for talhao in talhoes:
        st.subheader(talhao["nome"])
        clima = clima_por_talhao(talhao)

        if clima is None:
            st.write("Sem coordenadas cadastradas ou clima indisponível no momento.")
            continue

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Temperatura", f"{clima['temperatura_c']} °C")
        col2.metric("Chuva", f"{clima['precipitacao_mm']} mm")
        col3.metric("Vento", f"{clima['vento_kmh']} km/h")
        col4.metric("Umidade", f"{clima['umidade_pct']} %")

        for alerta in avaliar_risco_climatico(clima):
            st.warning(f"⚠ {alerta}")

with aba_cadastro:
    st.subheader("Cadastrar novo talhão")
    with st.form("form_novo_talhao", clear_on_submit=True):
        nome = st.text_input("Nome do talhão")
        cultura = st.text_input("Cultura")
        area = st.number_input("Área (hectares)", min_value=0.0, step=0.1)
        latitude = st.number_input("Latitude", value=0.0, format="%.4f")
        longitude = st.number_input("Longitude", value=0.0, format="%.4f")
        enviado = st.form_submit_button("Cadastrar")

        if enviado:
            if not nome or not cultura:
                st.error("Preencha ao menos o nome e a cultura.")
            else:
                criar_talhao(nome, area, cultura, latitude=latitude, longitude=longitude)
                st.success(f"Talhão '{nome}' cadastrado com sucesso!")
                st.rerun()  # recarrega a página pra atualizar as outras abas
