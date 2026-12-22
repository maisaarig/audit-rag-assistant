import json, sys, time, unicodedata
from rag import ask, format_source

K = int(sys.argv[1]) if len(sys.argv) > 1 else 4  
REFUSAL = "je ne trouve pas cette information"


def norm(text):
    """Lowercase, remove accents and unify apostrophes/spaces so 'Explicabilité' == 'explicabilite'."""
    text = text.replace("’", "'").replace("\u00a0", " ").replace("\u202f", " ")
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


with open("eval_questions.json", encoding="utf-8") as f:
    questions = json.load(f)

results = []
for q in questions:
    start = time.time()
    answer, hits = ask(q["question"], k=K)
    duration = time.time() - start

    sources = [format_source(h) for h in hits]
    refused = REFUSAL in norm(answer)
    r = {"id": q["id"], "type": q["type"], "question": q["question"], "answer": answer,
         "sources": sources, "refused": refused, "time_s": round(duration, 1)}

    if q["type"] == "factuelle":
        pages = q["page"] if isinstance(q["page"], list) else [q["page"]]  # a fact can be on several pages
        r["retrieval_hit"] = any(f'{q["fichier"]} p.{p}' in sources for p in pages)
        r["keywords_found"] = [kw for kw in q["mots_cles"] if norm(kw) in norm(answer)]
        r["ok"] = not refused and len(r["keywords_found"]) == len(q["mots_cles"])
    else: 
        r["ok"] = refused

    results.append(r)
    status = "OK " if r["ok"] else "KO "
    extra = f'retrieval={"hit" if r.get("retrieval_hit") else "miss"}' if q["type"] == "factuelle" else "trap"
    print(f'[{status}] Q{q["id"]} ({extra}, {r["time_s"]} s) {q["question"]}')

facts = [r for r in results if r["type"] == "factuelle"]
traps = [r for r in results if r["type"] != "factuelle"]

print("\n" + "=" * 60)
print(f"k = {K}  |  {len(facts)} factual questions, {len(traps)} trap questions")
print(f"Retrieval hit rate : {sum(r['retrieval_hit'] for r in facts)}/{len(facts)}")
print(f"Correct answers    : {sum(r['ok'] for r in facts)}/{len(facts)}")
print(f"Wrong refusals     : {sum(r['refused'] for r in facts)}/{len(facts)}")
print(f"Traps refused      : {sum(r['ok'] for r in traps)}/{len(traps)}")
print(f"Average time       : {sum(r['time_s'] for r in results) / len(results):.1f} s/question")

with open(f"results_k{K}.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print(f"Details saved in results_k{K}.json")