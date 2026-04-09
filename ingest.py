# Langchain - orchestration framework for LLMs
# Other orchestration frameworks include: LlamaIndex, Semantic Kernel, Haystack, etc.

#Text splitter: Break large text into smaller chunks 
from langchain_text_splitters import RecursiveCharacterTextSplitter

#Document Loaders: Load raw data (PDFs)
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.document_loaders import PyPDFLoader

# Chunking Strategy: 
# if you have unstructured documents like PPT, Word Docs, etc., use unstructured library. It helps extract text in a better way.

#Vector DB: Store and search embeddings
from langchain_community.vectorstores import Qdrant

#Embeddings: Convert text -> vectors (number)
from langchain_community.embeddings import SentenceTransformerEmbeddings


embeddings = SentenceTransformerEmbeddings(model_name = "neuml/pubmedbert-base-embeddings")
#neuml - text AI. Its a library: txt AI. Helps with natural language processing tasks, semantic search, different entity recognition kind of tasks.

# This loads a model from HuggingFace.
# Takes text like: "Cancer treatment options"
# Converts into: [0.123, -0.98, 0.44, ...]
# These vectors capture semantic meaning
# Key idea: Similar meaning → similar vectors

print(embeddings)

loader = DirectoryLoader(
    'Data', 
    glob="**/*.pdf", 
    show_progress=True, 
    loader_cls=PyPDFLoader)
# Goes to Data/ folder
# Finds all PDFs (**/*.pdf)
# Uses PyPDFLoader to read them

documents = loader.load()
# documents = list of objects
# Document(
#   page_content="text from PDF...",
#   metadata={"source": "file.pdf", "page": 1}
# )

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000, # 1000 characters 
    chunk_overlap = 100,  # Prevents losing context between chunks
    # Chunk 1: ABCDEFGHIJ
    # Chunk 2:      FGHIJKLMN  
)
# Recursive”?
# It tries splitting by: paragraphs, sentences, words
# Keeps chunks meaningful (not random cuts)

texts = text_splitter.split_documents(documents)
# Each PDF → many chunks

url = "http://localhost:6333/dashboard"

qdrant = Qdrant.from_documents(
    texts,
    embeddings,
    url=url,
    prefer_grpc = False,
    collection_name="vector_database"
)

print("Vector Database is Created!")