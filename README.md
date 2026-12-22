# audit-rag-assistant
1st RAG project: Audit tool that answers questions related to public audit reports (+sources)

## Tools
- **RAG** (Retrieval-Augmented Generation): retrieves the relevant extracts, then generates an answer from them only
- **Ollama**: free open-source tool to download and run LLMs locally
- **Mistral 7B**: free open-source language model (answers)
- **bge-m3**: multilingual embedding model (search)
- **Streamlit**: web interface


## Folder Structure:
```
audit-rag-assistant/
├── data/                  # the PDFs
├── ingest.py              # loading, chunking, embeddings --> vector store
├── rag.py                 # question → answer
├── evaluate.py            # evaluation (retrieval, accuracy, refusals)
├── eval_questions.json    # test questions (factuelle vs piège)
├── results_k3.json        
├── results_k4.json
├── results_k6.json
├── app.py                 # Streamlit interface
├── style.css             
├── requirements.txt      
└── README.md
```

## How to run

### 1. Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com/download) installed and running
- Download the two models:
```
ollama pull mistral
ollama pull bge-m3
```

### 2. Install
```
git clone https://github.com/maisaarig/audit-rag-assistant.git
cd audit-rag-assistant
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows (PowerShell)
# source .venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
```

### 3. Index the documents (once)
Put the PDFs in `data/`, then:
```
python ingest.py
```
This creates `chunks.json` and `vector_store.json`. It takes a while on CPU ... :( 

### 4. Use it
```
python -m streamlit run app.py
```
Then open http://localhost:8501

## Documents used (Cour des comptes)
- [L'accessibilité des services publics numériques de l'État pour les personnes en situation de handicap](https://www.ccomptes.fr/fr/publications/laccessibilite-des-services-publics-numeriques-de-letat-pour-les-personnes-en) (18.06.2026)
- [La Commission nationale de l'informatique et des libertés](https://www.ccomptes.fr/fr/publications/la-commission-nationale-de-linformatique-et-des-libertes) (04.06.2026)
- [France Travail et l'intelligence artificielle](https://www.ccomptes.fr/fr/publications/france-travail-et-lintelligence-artificielle) (08.01.2026)
- [La sécurité informatique des établissements de santé](https://www.ccomptes.fr/fr/publications/la-securite-informatique-des-etablissements-de-sante) (03.01.2025)
- [L'intelligence artificielle dans les politiques publiques : l'exemple du ministère de l'économie et des finances](https://www.ccomptes.fr/fr/publications/lintelligence-artificielle-dans-les-politiques-publiques-lexemple-du-ministere-de) (22.10.2024)

## Evaluation
Evaluated on 18 questions (15 factual, 3 out-of-scope): 100% retrieval hit rate, 11/15 correct answers under strict keyword matching (~12/15 after manual review), 3/3 out-of-scope questions refused at k=4. Increasing context to k=6 reduced accuracy to 8/15 and caused a hallucination (ANS vs ANSSI budget confusion), illustrating the precision/noise trade-off.

