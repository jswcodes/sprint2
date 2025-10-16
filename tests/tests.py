# ----- AU_MEDICARE Tests -----
import pytest
from presidio_analyzer import AnalyzerEngine

engine = AnalyzerEngine()

@pytest.mark.parametrize("text", [
    "Medicare number: 1234 56789 1",
    "AU Medicare: 1234567891"
])
def test_au_medicare_positive(text):
    results = engine.analyze(text=text, language="en")
    assert any(r.entity_type == "AU_MEDICARE" for r in results), f"Should detect AU_MEDICARE in: {text}"

@pytest.mark.parametrize("text", [
    "Medicare 1234 5678 1",       # too short
    "Medicare 1234 56789 12",     # too long
    "Credit card: 4111 1111 1111 1111",  # wrong pattern
    "Email: test@example.com"     # unrelated text
])
def test_au_medicare_negative(text):
    results = engine.analyze(text=text, language="en")
    assert not any(r.entity_type == "AU_MEDICARE" for r in results), f"Should NOT detect AU_MEDICARE in: {text}"
