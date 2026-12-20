# Frontend — Sistema de Manutenção Preditiva para Motores Elétricos

## 1. Sobre o projeto

O frontend é responsável pela interface de interação entre o usuário e o Sistema de Manutenção Preditiva para Motores Elétricos.

Por meio da interface, o usuário pode informar os dados nominais do motor, inserir as medições dos sensores, visualizar a classificação gerada pelo modelo de Machine Learning, registrar uma avaliação técnica e consultar o histórico de análises.

A interface foi desenvolvida utilizando HTML, CSS e JavaScript.

## 2. Tecnologias utilizadas

- HTML5
- CSS3
- JavaScript

## 3. Estrutura de diretórios

```text
frontend/
├── index.html
├── style.css
└── script.js
```

## 4. Funcionamento da interface

A aplicação possui diferentes telas que orientam o usuário durante o processo de análise.

### Tela inicial

Apresenta as opções principais:

- Fazer análise do motor.
- Consultar análises anteriores.

### Dados nominais do motor

Permite informar os dados nominais do equipamento, quando disponíveis:

- Potência nominal (kW).
- Tensão nominal (V).
- Corrente nominal (A).
- Frequência (Hz).
- Rotação (RPM).

### Dados medidos pelos sensores

Solicita as informações utilizadas pelo modelo de Machine Learning:

- Tensão medida (V).
- Corrente medida (A).
- Temperatura (°C).
- Vibração (mm/s).

### Processamento e resultado

Após o envio dos dados, a interface apresenta uma tela de carregamento durante o processamento da solicitação pelo backend.

Em seguida, exibe a classificação prevista pelo modelo de Machine Learning.

### Avaliação técnica

O usuário pode confirmar a classificação apresentada pelo modelo ou reprovar a previsão.

Caso a previsão seja reprovada, é disponibilizada uma tela para informar:

- Classificação atribuída pelo técnico.
- Observação técnica.

A avaliação é armazenada junto com a previsão original do modelo.

### Histórico de análises

Apresenta os registros armazenados no banco de dados, permitindo visualizar:

- Dados nominais do motor.
- Medições dos sensores.
- Classificação prevista pelo Machine Learning.
- Data e hora da previsão.
- Classificação atribuída pelo técnico.
- Data e hora da avaliação técnica.
- Observação registrada.

As classificações do modelo e do técnico são apresentadas lado a lado para facilitar a comparação.

## 5. Comunicação com o backend

A interface utiliza JavaScript para realizar requisições HTTP à API desenvolvida em Flask.

O endereço utilizado na aplicação é:

```javascript
const API_BASE_URL = "http://127.0.0.1:5000";
```

As principais operações realizadas são:

| Método | Endpoint | Finalidade |
|---|---|---|
| POST | `/prever` | Enviar os dados do motor para classificação. |
| POST | `/analises` | Salvar a análise e a avaliação técnica. |
| GET | `/analises` | Consultar o histórico de análises. |

## 6. Como executar o frontend

O frontend pode ser aberto diretamente pelo navegador ou servido pelo próprio backend Flask.

Independentemente da opção escolhida, o backend precisa estar em execução para que as funcionalidades de previsão, gravação e consulta do histórico funcionem.

### Opção 1 — Abrir diretamente pelo navegador

Abra o arquivo `index.html` no navegador.

### Opção 2 — Executar pelo Flask

Na raiz do projeto, ative o ambiente virtual e inicie o backend.

**Linux e macOS:**

```bash
source .venv/bin/activate
python3 backend/app.py
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
python backend/app.py
```

**Windows CMD:**

```cmd
.venv\Scripts\activate.bat
python backend/app.py
```

Acesse pelo navegador:

```text
http://127.0.0.1:5000
```

## 7. Observações

O frontend foi desenvolvido como parte do MVP da Sprint Qualidade de Software, Segurança e Sistemas Inteligentes da Pontifícia Universidade Católica do Rio de Janeiro (PUC-Rio).

A interface não realiza o treinamento nem a classificação dos dados localmente. Essas operações são executadas pelo backend, que utiliza o modelo de Machine Learning previamente treinado e exportado.
