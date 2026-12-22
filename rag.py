import os
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.vectorstores import InMemoryVectorStore

#embedding model
emb = OllamaEmbeddings(model="bge-m3")

db = InMemoryVectorStore.load("vector_store.json", embedding=emb)
#local llm via Ollam
llm = ChatOllama(model="mistral", temperature=0)

PROMPT = """Tu es un assistant d'audit. Réponds uniquement à partir des extraits ci-dessous.
Si la réponse n'y est pas, dis exactement : « Je ne trouve pas cette information dans les documents. »
Cite la source (fichier et page) de chaque information, entre crochets. Exemple de citation : [rapport.pdf p.12]

Extraits :
{context}

Question : {question}

Réponse :"""


def format_source(doc):
    """Return 'file.pdf p.12' from a chunk's metadata."""
    source = os.path.basename(doc.metadata.get("source", "inconnu"))
    page = doc.metadata.get("page")
    return f"{source} p.{page + 1}" if isinstance(page, int) else source


def ask(question, k=4):
    """Retrieve the k closest chunks, then ask the LLM to answer from them only."""
    hits = db.similarity_search(question, k=k)
    context = "\n\n".join(f"[{format_source(h)}]\n{h.page_content}" for h in hits)
    answer = llm.invoke(PROMPT.format(context=context, question=question)).content
    return answer, hits


if __name__ == "__main__":
    questions = [
        "Que veut dire Intelligence artificielle générative ?",
        "Quel est le budget de la NASA ?", 
    ]
    for q in questions:
        answer, hits = ask(q)
        print("=" * 80)
        print("QUESTION :", q)
        print("\nRÉPONSE :\n", answer)
        print("\nSOURCES RÉCUPÉRÉES :")
        for h in hits:
            print(" -", format_source(h))