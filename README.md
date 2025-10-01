# API do Agente de IA - Lembre-me App

Esta API é o assistente de IA do projeto "Lembre-me App". Ela foi construída em Python e utiliza a biblioteca LangGraph para orquestrar um agente inteligente capaz de interpretar linguagem natural.

O principal objetivo desta API é receber mensagens de texto (originadas do WhatsApp), processá-las para entender a intenção do usuário (como criar um evento ou um lembrete) e extrair as informações relevantes.

## Tecnologias Principais

- **Python**: Linguagem de programação base.
- **FastAPI**: Framework web para a construção da API.
- **LangGraph**: Para criar o fluxo de estados e a lógica do agente de forma robusta e modular.
- **OpenAI API**: Utilizada como o modelo de linguagem (LLM) que dá a capacidade de compreensão ao agente.
- **Docker**: Para containerização e fácil deploy da aplicação.

## Estrutura do Projeto

O código-fonte está organizado da seguinte forma:

```
/
├── src/
│   ├── agent/         # Lógica do agente com LangGraph (grafo, nós, estados, prompts)
│   ├── clients/       # Clientes para APIs externas (ex: OpenAI)
│   ├── controllers/   # Endpoints da API (rotas)
│   ├── schemas/       # Esquemas Pydantic para validação de dados
│   └── services/      # Lógica de negócio que conecta as rotas ao agente
├── .env.exemple       # Exemplo de arquivo para variáveis de ambiente
├── Dockerfile         # Instruções para construir a imagem Docker
├── main.py            # Ponto de entrada da aplicação FastAPI
├── requirements.txt   # Dependências do projeto
└── ...
```

## Configuração

1.  **Variáveis de Ambiente**:
    - Renomeie o arquivo `.env.exemple` para `.env`.
    - Abra o arquivo `.env` e preencha as variáveis necessárias. No mínimo, a `OPENAI_API_KEY` é obrigatória.

    ```env
    OPENAI_API_KEY="sua_chave_da_api_aqui"
    ```

2.  **Instalação de Dependências**:
    - É recomendado usar um ambiente virtual.
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```
    - Instale as bibliotecas necessárias:
    ```bash
    pip install -r requirements.txt
    ```

## Como Executar

### 1. Modo de Desenvolvimento

Para iniciar o servidor localmente com recarregamento automático:

```bash
uvicorn main:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`.

### 2. Usando Docker

Para executar a aplicação em um container Docker:

1.  **Construa a imagem:**
    ```bash
    docker build -t lembreme-agent-api .
    ```

2.  **Execute o container:**
    ```bash
    docker run -p 8000:8000 --env-file .env lembreme-agent-api
    ```
