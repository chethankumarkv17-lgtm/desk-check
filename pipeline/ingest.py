
import json
import pathlib


def load_chunks(data_dir="data"):

    chunks = {}

    for path in pathlib.Path(data_dir).glob("*.json"):

        data = json.loads(path.read_text(encoding="utf-8"))

        for i, item in enumerate(data):

            chunk_id = f"{path.stem}-{i}"

            chunks[chunk_id] = item["text"]

    return chunks
