# Agente Futebol RAG

Projeto em Python que usa LangChain, OpenAI e ChromaDB para criar um agente RAG capaz de responder perguntas sobre as regras oficiais do futebol a partir de um documento PDF.

## Como Funciona

O script `main.py` executa o fluxo abaixo:

1. Carrega o arquivo `documentos/regras_futebol.pdf`.
2. Divide o conteúdo do PDF em pequenos trechos.
3. Gera embeddings com o modelo `text-embedding-3-small` da OpenAI.
4. Armazena os vetores em uma base local ChromaDB.
5. Usa um retriever para buscar os trechos mais relevantes.
6. Responde à pergunta usando o modelo `gpt-4o-mini`.

## Estrutura do Projeto

```text
.
├── documentos/
│   └── regras_futebol.pdf
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requisitos

- Python 3.10 ou superior
- Conta na OpenAI com uma chave de API válida

## Instalação

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No Linux/macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Configuração

Copie o arquivo de exemplo de variáveis de ambiente:

```bash
cp .env.example .env
```

No Windows PowerShell, se preferir:

```powershell
Copy-Item .env.example .env
```

Depois edite o arquivo `.env` e informe sua chave:

```env
OPENAI_API_KEY=sua-chave-da-openai
```

## Execução

Com o ambiente virtual ativado, execute:

```bash
python main.py
```

O script fará uma pergunta de teste:

```text
Um jogador pode usar a mão para marcar um gol?
```

Em seguida, exibirá a resposta do agente e os trechos do PDF usados como contexto.

## Arquivos Gerados

A pasta `chroma_db/` é criada automaticamente para armazenar a base vetorial local. Ela não precisa ser enviada para o GitHub, pois pode ser recriada a partir do PDF.

## Segurança

Nunca envie o arquivo `.env` para o GitHub. Ele deve conter apenas informações locais e sensíveis, como `OPENAI_API_KEY`.

Se uma chave de API já tiver sido exposta em algum arquivo local ou commit, revogue essa chave no painel da OpenAI e gere uma nova.
