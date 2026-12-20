# Backend — Sistema de Manutenção Preditiva para Motores Elétricos

## 1. Sobre o projeto

O backend é responsável pelo processamento das solicitações da aplicação, integração com o modelo de Machine Learning, validação dos dados recebidos e armazenamento das análises realizadas.

A aplicação foi desenvolvida em Python utilizando Flask, com banco de dados SQLite para persistência das informações.

O modelo de classificação Decision Tree é carregado a partir de um arquivo exportado durante a etapa de treinamento no Google Colab.

## 2. Tecnologias utilizadas

- Python 3.12
- Flask
- SQLite
- Joblib
- Pytest
- Scikit-Learn

## 3. Estrutura de diretórios

```text
backend/
├── app.py
├── database.py
├── models/
│   ├── modelo_decision_tree.joblib
│   ├── modelo_knn.joblib
│   ├── modelo_naive_bayes.joblib
│   ├── modelo_svm.joblib
│   └── metadados_modelo.json
└── tests/
│   ├── test_app.py
│   ├── test_modelo.py
```

## 4. Funcionamento

O backend recebe os dados enviados pelo frontend, realiza as validações necessárias e utiliza o modelo de Machine Learning para classificar as condições do motor elétrico.

A classificação prevista é retornada ao frontend e pode ser armazenada junto com a avaliação realizada pelo técnico.

O sistema também disponibiliza consultas ao histórico de análises registradas.

## 5. Endpoints da API

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Disponibiliza a interface inicial do sistema. |
| POST | `/prever` | Recebe os dados do motor e retorna a classificação prevista pelo modelo. |
| POST | `/analises` | Registra uma análise e sua avaliação técnica. |
| GET | `/analises` | Retorna o histórico de análises armazenadas. |
| PUT | `/analises/<id_analise>/avaliacao` | Atualiza a avaliação técnica de uma análise existente. |

## 6. Banco de dados

O sistema utiliza SQLite para armazenar as análises realizadas.

A tabela `analises` registra informações como:

- Dados nominais do motor, quando informados.
- Medições dos sensores.
- Classificação prevista pelo Machine Learning.
- Modelo e versão utilizados.
- Classificação atribuída pelo técnico.
- Observação técnica.
- Data e hora da previsão.
- Data e hora da avaliação técnica.

Os horários da previsão do modelo e da avaliação do técnico são armazenados separadamente.

## 7. Modelo de Machine Learning

O modelo utilizado na aplicação é uma Árvore de Decisão (Decision Tree), treinada e avaliada no Google Colab.

O arquivo exportado é carregado pelo backend utilizando a biblioteca Joblib.

Os dados utilizados para a previsão são:

- Tensão medida (V).
- Corrente medida (A).
- Temperatura (°C).
- Vibração (mm/s).

O modelo retorna uma das seguintes classificações:

- Normal.
- Low.
- Moderate.
- High.

Os arquivos dos demais modelos treinados também são mantidos no diretório `models` para comparação e testes automatizados.

## 8. Testes automatizados

O projeto utiliza Pytest para executar testes automatizados.

Os testes verificam o funcionamento da aplicação e avaliam o desempenho dos modelos de classificação.

Os modelos são avaliados considerando as seguintes métricas:

- Accuracy (acurácia).
- Precision (precisão).
- Recall (revocação).
- F1-score.

O limite mínimo de aprovação definido no projeto é de 98% para cada métrica.

Para executar os testes a partir da raiz do projeto:

**Linux e macOS:**

```bash
PYTHONPATH=backend python3 -m pytest backend/tests/ -v -s
```

**Windows PowerShell:**

```powershell
$env:PYTHONPATH="backend"
python -m pytest backend/tests/ -v -s
```

**Windows CMD:**

```cmd
set PYTHONPATH=backend
python -m pytest backend/tests/ -v -s
```

Os modelos candidatos que não atingem os critérios estabelecidos são reprovados nos testes de desempenho.

## 9. Como executar o backend

Os comandos abaixo devem ser executados a partir da raiz do projeto.

### 9.1. Criar o ambiente virtual

**Linux e macOS:**

```bash
python3 -m venv .venv
```

**Windows:**

```powershell
python -m venv .venv
```

### 9.2. Ativar o ambiente virtual

**Linux e macOS:**

```bash
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
.venv\Scripts\activate.bat
```

### 9.3. Instalar as dependências

Com o ambiente virtual ativado:

```bash
python -m pip install -r backend/requirements.txt
```

### 9.4. Iniciar a aplicação

**Linux e macOS:**

```bash
python3 backend/app.py
```

**Windows:**

```powershell
python backend/app.py
```

Por padrão, o servidor Flask é disponibilizado em:

```text
http://127.0.0.1:5000
```

## 10. Observações

O backend foi desenvolvido como parte do MVP da Sprint Qualidade de Software, Segurança e Sistemas Inteligentes da Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio).

A aplicação utiliza dados informados pelo usuário e medições de sensores para gerar uma classificação estimada das condições do motor. A avaliação do técnico é armazenada separadamente, permitindo a comparação entre a previsão do modelo e a análise humana.
