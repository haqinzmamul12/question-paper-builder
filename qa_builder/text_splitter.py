# qa_builder/text_splitter.py

from langchain.text_splitter import RecursiveCharacterTextSplitter

def split_text(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> list:
    """
    Splits long text into smaller overlapping chunks.

    Args:
        text (str): The full input text.
        chunk_size (int): Max characters per chunk.
        chunk_overlap (int): Overlap between chunks.

    Returns:
        list: List of text chunks.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ".", "!", "?", " ", ""]
    )
    chunks = splitter.split_text(text)
    return [chunk.strip() for chunk in chunks if chunk.strip()]
