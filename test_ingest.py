
from pipeline.ingest import load_chunks


chunks = load_chunks()

print("TOTAL CHUNKS:", len(chunks))

print("\nLOADED DATA:")

for chunk_id, text in chunks.items():
    print(chunk_id, ":", text)
