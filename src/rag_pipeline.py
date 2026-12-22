import re
import uuid

def count_tokens(text):
    try:
        import tiktoken
        return len(tiktoken.get_encoding("cl100k_base").encode(text))
    except Exception:
        return len(re.findall(r"\S+", text))

def chunk_text(text, chunk_size=450, overlap=75):
    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Require chunk_size > overlap >= 0")
    try:
        import tiktoken
        enc = tiktoken.get_encoding("cl100k_base")
        tokens = enc.encode(text); result = []; start = 0
        while start < len(tokens):
            end = min(start + chunk_size, len(tokens))
            piece = enc.decode(tokens[start:end]).strip()
            if piece: result.append(piece)
            if end == len(tokens): break
            start = end - overlap
        return result
    except Exception:
        words = re.findall(r"\S+", text); result = []; start = 0
        while start < len(words):
            end = min(start + chunk_size, len(words)); result.append(" ".join(words[start:end]))
            if end == len(words): break
            start = end - overlap
        return result

def stable_chunk_id(source, page, section, chunk_index, text):
    value = f"{source}|{page}|{section}|{chunk_index}|{text}"
    return str(uuid.uuid5(uuid.NAMESPACE_URL, value))

def describe_chunk(chunk):
    meta = chunk["metadata"]
    return f'{meta["source"]}, page {meta["page"]}, section \"{meta["section"]}\", chunk {meta["chunk_index"]}'

def fit_context(chunks, budget):
    selected = []; used = 0
    for chunk in chunks:
        value = chunk["text"] if isinstance(chunk, dict) else str(chunk)
        size = count_tokens(value)
        if used + size <= budget:
            selected.append(chunk); used += size
        else:
            break
    return selected
