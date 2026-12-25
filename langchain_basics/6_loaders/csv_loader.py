from pathlib import Path

from langchain_community.document_loaders import CSVLoader

SAMPLES = Path(__file__).resolve().parents[2] / 'samples'

loader = CSVLoader(file_path=SAMPLES / 'students.csv')

docs = loader.load()

print(len(docs))
print(docs[1])
