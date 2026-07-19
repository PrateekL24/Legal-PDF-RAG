import json

with open("data/processed/Ayodhya_Judgment_2019_chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

for chunk in chunks:
    if chunk["section"] == "PART Q":
        print("=" * 80)
        print("Page :", chunk["page"])
        print("Chunk :", chunk["chunk_id"])
        print(chunk["text"][:1000])