# Sistema de Manutenção Preditiva para Motores Elétricos

Sistema desenvolvido para o MVP da Sprint Qualidade de Software, Segurança e Sistemas Inteligentes da Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio), com o objetivo de aplicar técnicas de Machine Learning na classificação das condições operacionais de motores elétricos a partir de dados de sensores.

A aplicação permite informar características nominais do motor e dados coletados em campo, realizar uma previsão por meio de um modelo de Machine Learning e registrar avaliações técnicas para acompanhamento das análises.

## Objetivo do projeto

Desenvolver uma aplicação Full Stack integrada a um modelo de Machine Learning capaz de classificar condições operacionais de motores elétricos, contribuindo para a identificação de possíveis situações de risco e apoiando decisões relacionadas à manutenção.

## Funcionalidades

- Entrada de dados nominais do motor elétrico.
- Entrada de dados operacionais coletados por sensores.
- Classificação automática utilizando Machine Learning.
- Apresentação do resultado da previsão.
- Confirmação ou contestação da previsão por um técnico.
- Registro do histórico de análises.
- Armazenamento de forma distinta da previsão e da avaliação técnica.

## Tecnologias utilizadas

**Machine Learning e análise de dados**
- Python
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- Google Colab

**Backend**
- Python
- Flask
- SQLite
- Pytest

**Frontend**
- HTML5
- CSS3
- JavaScript

## Modelo de Machine Learning

Foram avaliados quatro algoritmos de classificação:

- K-Nearest Neighbors (KNN)
- Árvore de Decisão (Decision Tree)
- Naive Bayes
- Support Vector Machine (SVM)

O processo de treinamento contempla divisão dos dados em conjuntos de treino e teste, padronização quando necessária, validação cruzada, otimização de hiperparâmetros e comparação de métricas de desempenho.

O modelo selecionado para integração com a aplicação foi a **Árvore de Decisão (Decision Tree)**.

O modelo treinado é exportado no formato `.joblib` e carregado pelo backend para realizar as previsões.

### Acessar o notebook de treinamento

[![Abrir no Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/leosantosmeister-ux/projeto_manutencao_preditiva_motores_eletricos/blob/main/notebook/treinamento_modelo_manutencao_preditiva_motores_eletricos.ipynb)

[Visualizar notebook no GitHub](notebook/treinamento_modelo_manutencao_preditiva_motores_eletricos.ipynb)

## Dataset

Foi utilizado o dataset **Industrial Motor Data**, disponibilizado no Kaggle por danielpetrova.

O conjunto de dados preparado possui 8.000 registros e cinco colunas:

- Tensão elétrica (voltage_v).
- Corrente elétrica (current_a).
- Temperatura (temperature_c).
- Vibração (vibration_mm_s).
- Classificação (label).

As classificações utilizadas são:

- Normal
- Low
- Moderate
- High

O dataset está disponível na pasta `dataset/` deste repositório.

## Estrutura do projeto

```text
projeto_manutencao_preditiva_motores_eletricos/
│
├── dataset/
│
├── notebook/
│   └── treinamento_modelo_manutencao_preditiva_motores_eletricos.ipynb
│
├── backend/
│   ├── models/
│   ├── tests/
│   ├── app.py
│   ├── database.py
│   ├── requirements.txt
│   └── README.md
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── README.md
│
├── .gitignore
└── README.md
```

## Como executar o projeto

### 1. Backend

É necessário ter Python instalado.

No terminal, acesse a pasta do projeto e crie o ambiente virtual:

```bash
python3 -m venv .venv
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
python3 -m pip install -r backend/requirements.txt
```

Inicie o servidor:

```bash
python3 backend/app.py
```

O backend ficará disponível em:

`http://127.0.0.1:5000`

O banco de dados SQLite é inicializado automaticamente pela aplicação.

### 2. Frontend

Com o backend em execução, abra o arquivo `frontend/index.html` em um navegador.

A aplicação utilizará o backend local para realizar as previsões e registrar as análises.

## Testes

O projeto utiliza Pytest para verificar o funcionamento da aplicação e o desempenho do modelo de Machine Learning.

Foi definido o limite mínimo de 98% para as métricas de desempenho utilizadas na avaliação do modelo.

Para executar os testes, utilize:

```bash
PYTHONPATH=backend python3 -m pytest backend/tests/ -v
```

## Segurança e privacidade dos dados

A aplicação trabalha principalmente com informações técnicas e operacionais dos motores elétricos, como tensão, corrente, temperatura e vibração.

Como boa prática, recomenda-se coletar apenas os dados necessários ao funcionamento do sistema e evitar o armazenamento de informações pessoais ou identificadores que possam expor clientes, empresas, instalações ou operadores.

O backend realiza validações dos dados recebidos. Para uma implantação em ambiente de produção, também seriam necessários mecanismos adicionais, como autenticação, controle de acesso, comunicação HTTPS e proteção do banco de dados contra acessos não autorizados.

Essas medidas contribuem para preservar a confidencialidade, a integridade e a disponibilidade das informações.

## Considerações finais

O projeto integra conceitos de Machine Learning e desenvolvimento Full Stack em uma aplicação voltada à manutenção preditiva de motores elétricos.

A solução demonstra o processo de preparação dos dados, treinamento e avaliação de modelos, integração do modelo selecionado ao backend e desenvolvimento de uma interface para utilização e registro das análises.

---

**Projeto acadêmico — Pós-graduação em Engenharia de Software | PUC-Rio**
