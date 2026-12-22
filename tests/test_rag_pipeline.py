from src.rag_pipeline import chunk_text, stable_chunk_id, describe_chunk, fit_context

def test_chunking_returns_multiple_chunks():
    assert len(chunk_text("one two three four five six", 3, 1)) >= 2

def test_chunking_rejects_invalid_overlap():
    try: chunk_text("hello world", 2, 2)
    except ValueError: return
    raise AssertionError("Expected ValueError")

def test_stable_id_is_repeatable():
    assert stable_chunk_id("policy.pdf", 1, "Leave", 0, "12 days") == stable_chunk_id("policy.pdf", 1, "Leave", 0, "12 days")

def test_stable_id_changes_with_text():
    assert stable_chunk_id("policy.pdf", 1, "Leave", 0, "12") != stable_chunk_id("policy.pdf", 1, "Leave", 0, "15")

def test_describe_chunk_contains_source_and_page():
    item = {"metadata": {"source":"policy.pdf", "page":2, "section":"Leave", "chunk_index":0}}
    assert "policy.pdf" in describe_chunk(item) and "page 2" in describe_chunk(item)

def test_fit_context_respects_budget():
    items = [{"text":"one two"}, {"text":"three four five"}]
    assert len(fit_context(items, 2)) == 1
