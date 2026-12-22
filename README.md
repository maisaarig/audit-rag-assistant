# audit-rag-assistant
1st RAG project: Audit tool that answers questions related to public audit reports (+sources)

# Tools:
RAG: Retrieval-Augmented Generation 
Ollama: Free open-source tool for downloading and running LLMS directly on a local machine.
Mistral: Free open-source language model

# Folder Structure:
audit-rag-assistant/
├── data/            # the PDFs
├── ingest.py        # loading, chunking, embeddings
├── rag.py           # question → answer
├── evaluate.py      # evaluation
├── app.py           # Streamlit interface
├── eval_questions.json
└── README.md

# List of files used: 
L’accessibilité des services publics numériques de l’État pour les personnes en situation de handicap (18.06.2026): https://www.ccomptes.fr/fr/publications/laccessibilite-des-services-publics-numeriques-de-letat-pour-les-personnes-en

La Commission nationale de l’informatique et des libertés (04.06.2026):
https://www.ccomptes.fr/fr/publications/la-commission-nationale-de-linformatique-et-des-libertes

France Travail et l'intelligence artificielle (08.01.2026): 
https://www.ccomptes.fr/fr/publications/france-travail-et-lintelligence-artificielle

La sécurité informatique des établissements de santé (03.01.2025):
https://www.ccomptes.fr/fr/publications/la-securite-informatique-des-etablissements-de-sante

L’intelligence artificielle dans les politiques publiques : l’exemple du ministère de l’économie et des finances (22.10.2024):
https://www.ccomptes.fr/fr/publications/lintelligence-artificielle-dans-les-politiques-publiques-lexemple-du-ministere-de

# Initial Evaluation: retrieval, accuracy and hallucination control
Evaluated on 18 questions (15 factual, 3 out-of-scope): 100% retrieval hit rate, 11/15 correct answers under strict keyword matching (~12/15 after manual review), 3/3 out-of-scope questions refused at k=4. Increasing context to k=6 reduced accuracy to 8/15 and caused a hallucination (ANS vs ANSSI budget confusion), illustrating the precision/noise trade-off.


