from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def criar_base_vetorial():
    loader = TextLoader(
        "knowledge/suporte.txt",
        encoding="utf-8"
    )

    documentos = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    documentos = splitter.split_documents(documentos)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return Chroma.from_documents(
        documents=documentos,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )


def buscar_documentos(pergunta: str):
    banco = criar_base_vetorial()

    resultados = banco.similarity_search(
        pergunta,
        k=3
    )

    return resultados