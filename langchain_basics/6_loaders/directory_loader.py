from pathlib import Path

from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

SAMPLES = Path(__file__).resolve().parents[2] / 'samples'

loader = DirectoryLoader(
    path=SAMPLES / 'books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.lazy_load()

for document in docs:
    print(document.metadata)
