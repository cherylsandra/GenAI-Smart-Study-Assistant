import numpy as np
import faiss

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


# ==========================================
# LOAD EMBEDDING MODEL
# ==========================================

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# ==========================================
# EXTRACT TEXT FROM PDF
# ==========================================

def extract_pdf_text(pdf_file):

    reader = PdfReader(pdf_file)

    extracted_text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            extracted_text += page_text + "\n"

    return extracted_text


# ==========================================
# SPLIT TEXT INTO CHUNKS
# ==========================================

def split_text(text, chunk_size=500, overlap=100):

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# ==========================================
# GENERATE EMBEDDINGS
# ==========================================

def generate_embeddings(chunks):

    embeddings = embedding_model.encode(
        chunks,
        convert_to_numpy=True
    )

    return np.asarray(
        embeddings,
        dtype="float32"
    )


# ==========================================
# CREATE FAISS VECTOR DATABASE
# ==========================================

def create_vector_database(chunks):

    if not chunks:
        raise ValueError("No text chunks available.")

    embeddings = generate_embeddings(chunks)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index, embeddings


# ==========================================
# RETRIEVE RELEVANT DOCUMENT CHUNKS
# ==========================================

def retrieve_relevant_chunks(
    question,
    chunks,
    index,
    top_k=3
):

    if not chunks:
        return []

    question_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True
    )

    question_embedding = np.asarray(
        question_embedding,
        dtype="float32"
    )

    number_of_results = min(top_k, len(chunks))

    distances, indices = index.search(
        question_embedding,
        number_of_results
    )

    relevant_chunks = []

    for position in indices[0]:

        if 0 <= position < len(chunks):

            relevant_chunks.append(
                chunks[position]
            )

    return relevant_chunks


# ==========================================
# PREPARE DOCUMENT CONTEXT
# ==========================================

def prepare_document_context(relevant_chunks):

    return "\n\n".join(relevant_chunks)