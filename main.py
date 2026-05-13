from langchain_community.document_loaders import PyPDFLoader # Loader de documentos PDF
from langchain_community.vectorstores import Chroma # Banco vetorial
from langchain_openai import OpenAIEmbeddings # Embeddings
from langchain_openai import ChatOpenAI # LLM
from langchain_text_splitters import RecursiveCharacterTextSplitter # Divisão de texto em blocos
from langchain.chains import RetrievalQA # Cadeia RAG
from dotenv import load_dotenv # Carregar variáveis de ambiente

load_dotenv()

# Caminho do PDF com regras oficiais do futebol
CAMINHO_PDF = "./documentos/regras_futebol.pdf"

# Carrega o PDF
loader = PyPDFLoader(CAMINHO_PDF)
documents = loader.load()

# Quantidade de páginas carregadas
# print(f"Quantidade de páginas carregadas: {len(documents)}")

# Divide os documentos em chunks menores
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

# Quantidade de chunks gerados
# print(f"Quantidade de chunks gerados: {len(chunks)}")

# Inicializa embeddings
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    #openai_api_key=os.getenv("OPENAI_API_KEY")
)

# Cria o banco vetorial
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db/regras_futebol"
)

# Cria o retriever
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# Inicializa o modelo de linguagem
llm = ChatOpenAI(
    model="gpt-4o-mini",
    #openai_api_key=os.getenv("OPENAI_API_KEY")
)

# Cria a cadeia RAG
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    return_source_documents=True
)

# Pergunta de teste
pergunta = "Um jogador pode usar a mão para marcar um gol?"

# Executa a pergunta no agente RAG
resposta = qa_chain(pergunta)

print("Pergunta: ", pergunta)

print("\nResposta do Agente: ", resposta["result"])

print("\nTrechos utilizados como contexto:\n")

for i, doc in enumerate(resposta["source_documents"], start=1):
    print(f"--- Trecho{i} ---")
    print(f"Fonte: {doc.metadata.get('source', 'Documento desconhecido')}")
    print(f"Página: {doc.metadata.get('page', 'N/A')}")
    print('Conteúdo: ')
    print(doc.page_content)
    print("\n")
