from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader

SAMPLES = Path(__file__).resolve().parents[2] / 'samples'

loader = PyPDFLoader(SAMPLES / 'books' / 'neural_networks.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)
