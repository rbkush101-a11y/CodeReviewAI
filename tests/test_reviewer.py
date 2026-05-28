from src.reviewer import _parse_sections


def test_parse_sections_basic():
    sample = """
Errors:
- bug1
- bug2

Improvements:
- imp1

Best practices:
- best1
""".strip()

    r = _parse_sections(sample)
    assert "bug1" in r.errors_md
    assert "imp1" in r.improvements_md
    assert "best1" in r.best_practices_md

