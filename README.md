</span>

<div align="center">
<img src="<img width="1426" height="729" alt="Image" src="https://github.com/user-attachments/assets/16f23e49-02ae-46de-8f2b-15ee3c652a61" />
</div>

<p align="center">

# 🌾 Agro Monitor

**Sistema inteligente para gestão agrícola, monitoramento de produtividade e alertas climáticos em tempo real.**

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

---

### 📱 Conecte-se comigo
[![TikTok](https://img.shields.io/badge/TikTok-miguelzinplf-000000?style=for-the-badge&logo=tiktok&logoColor=white)](https://www.tiktok.com/@miguelzinplf)
[![Instagram](https://img.shields.io/badge/Instagram-miguelzinplf-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/miguelzinplf)

</div>

---

## 📌 Sobre o Projeto

O **Agro Monitor** é uma solução completa desenvolvida em **Python** e **Streamlit** projetada para otimizar o acompanhamento do ciclo produtivo agrícola. O sistema permite cadastrar talhões com geolocalização, acompanhar a produtividade por hectare, registrar a aplicação de insumos e monitorar o clima em tempo real com alertas de risco.

### 🚀 Funcionalidades Principais

- 📍 **Gestão e Mapeamento de Talhões:** Cadastramento detalhado de áreas com nome, cultura, área em hectares e coordenadas geográficas (latitude/longitude).
- 📊 **Análise de Produtividade:** Gráficos interativos para acompanhamento de produção por hectare.
- ⚠️ **Alertas de Manejo:** Notificação automática para talhões que necessitam de novas aplicações de insumos.
- 🌤️ **Monitoramento Climático em Tempo Real:** Integração com a API Open-Meteo para dados instantâneos de temperatura, precipitação, vento e umidade.
- 🚨 **Alertas de Risco Climático:** Avisos automáticos sobre riscos de geada, chuvas fortes e ventos intensos (prevenção para pulverização).

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python
- **Interface Web:** Streamlit
- **Banco de Dados:** SQLite3
- **API Externa:** Open-Meteo API (dados meteorológicos em tempo real)
- **Requisições HTTP:** Requests

---

## 💻 Como Executar o Projeto

### Pré-requisitos
Certifique-se de ter o **Python 3.9+** e o **Git** instalados na sua máquina.

### Passos

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/Miguelkzz/agro-monitor.git](https://github.com/Miguelkzz/agro-monitor.git)
   cd agro-monitor
Crie e ative um ambiente virtual:Bash# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
Instale as dependências:Bashpip install -r requirements.txt
Execute a aplicação:Bashstreamlit run app/gui.py
📁 Estrutura do ProjetoPlaintextagro-monitor/
├── app/
│   ├── clima.py          # Integração com a API Open-Meteo e análise de riscos
│   ├── database.py       # Conexão e criação das tabelas SQLite
│   ├── gui.py            # Interface gráfica principal em Streamlit
│   ├── models.py         # Funções de CRUD para talhões, eventos e colheitas
│   └── relatorios.py     # Lógica de relatórios e produtividade
├── data/
│   └── safra.db          # Banco de dados SQLite
├── main.py               # Script CLI para testes rápidos
├── requirements.txt      # Dependências do projeto
└── README.md
📄 LicençaEste projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.  Desenvolvido por Miguelkzz 🚀
