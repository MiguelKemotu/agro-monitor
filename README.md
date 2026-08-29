</span>

<div align="center">
  <img src="https://github.com/user-attachments/assets/16f23e49-02ae-46de-8f2b-15ee3c652a61" width="1426" alt="Capa do Agro Monitor" />
</div>
<p align="center">

# 🌾 Agro Monitor

**Sistema inteligente para gestão agrícola, monitoramento de produtividade e alertas climáticos em tempo real.**

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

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
### 🟢 Opção 1: Rodando pelo Windows (Mais Simples)

#### Passo 1: Abrir a pasta no Terminal
1. Baixe o projeto e abra a pasta `agro-monitor` no seu computador.
2. Na parte de cima da pasta (onde fica escrito o endereço do caminho), clique na barra de texto.
3. Digite **`cmd`** e aperte a tecla **Enter**.
*(Uma janela preta do Prompt de Comando vai se abrir).*

#### Passo 2: Entrar no ambiente virtual (Modo isolado/venv)
Se você criou um ambiente virtual na pasta, ative-o com um dos comandos abaixo:

- **No Prompt de Comando (cmd):**
  ```cmd
  python -m venv venv
- **No Prompt de Comando (cmd):**
  ```cmd
  venv\Scripts\activate

(Se aparecer (venv) no começo da linha do terminal, deu certo!)

Passo 3: Instalar os programas necessários
- **Copie o comando abaixo, cole no terminal e aperte Enter:**
  ```cmd
  pip install -r requirements.txt

Passo 4: Abrir o sistema
- **Copie o comando abaixo, cole no terminal e aperte Enter:**
  ```cmd
  streamlit run streamlit_app.py

Pronto! O sistema vai abrir automaticamente uma aba no seu navegador de internet! 🎈

 ### Linux / macOS

- **Copie o comando abaixo, cole no terminal e aperte Enter:**
  ```Bash
  python -m venv venv

- **Copie o comando abaixo, cole no terminal e aperte Enter:**
  ```Bash
  source venv/bin/activate

- **Instale as dependências:**
  ```Bash
  pip install -r requirements.txt

- **Execute a aplicação:**
  ```Bash
  streamlit run app/gui.py


## 📁 Estrutura do Projeto

```text
agro-monitor/
├── app/
│   ├── clima.py          # Integração com a API Open-Meteo e análise de riscos
│   ├── database.py       # Conexão e criação das tabelas SQLite
│   ├── models.py         # Funções de CRUD para talhões, eventos e colheitas
│   └── relatorios.py     # Lógica de relatórios e produtividade
├── data/
│   └── safra.db          # Banco de dados SQLite
├── main.py               # Script CLI para testes rápidos
├── streamlit_app.py      # Interface gráfica principal em Streamlit
├── requirements.txt      # Dependências do projeto
└── README.md

 Desenvolvido por Miguelkzz 🚀
