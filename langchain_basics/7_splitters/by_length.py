from pathlib import Path

from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

SAMPLES = Path(__file__).resolve().parents[2] / 'samples'

loader = PyPDFLoader(SAMPLES / 'books' / 'machine_learning.pdf')

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=''
)

result = splitter.split_documents(docs)

print(result[1].page_content)
