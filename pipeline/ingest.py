
import json
import pathlib


def load_chunks(data_dir="data"):

    chunks = {}

    for path in pathlib.Path(data_dir).glob("*.json"):

        data = json.loads(path.read_text(encoding="utf-8"))

        for i, item in enumerate(data):

            chunk_id = f"{path.stem}-{i}"
            text = item["text"]

            # Identify the source from the document text
            if "Tesla" in text:
                source = "Tesla 2025 Form 10-K"
                source_type = "Annual filing"

            elif "Apple" in text:
                source = "Apple 2025 Form 10-K"
                source_type = "Annual filing"

            elif "Microsoft" in text:
                source = "Microsoft 2025 Annual Report"
                source_type = "Annual report"

            else:
                source = "Unknown source"
                source_type = "Unclassified"

            chunks[chunk_id] = {
                "text": text,
                "source": source,
                "source_type": source_type
            }

    return chunks
