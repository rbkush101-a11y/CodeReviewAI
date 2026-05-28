from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from openai import OpenAI


@dataclass(frozen=True)
class ReviewResult:
    errors_md: str
    improvements_md: str
    best_practices_md: str


def _build_prompt(code: str, language: Optional[str]) -> str:
    lang_hint = f"Language: {language}." if language else "Detect the language if possible."

    return f"""
You are an expert software engineer and code reviewer.
{lang_hint}

Review the code below. Provide three sections with clear bullet points:
1) Errors: compile/runtime/security/logic errors and any bugs.
2) Improvements: refactors, readability, performance, structure.
3) Best practices: style, testing, edge cases, maintainability, and security.

Requirements:
- Be specific and cite the exact problematic lines or snippets where possible.
- Keep it actionable.
- If there are no errors, say so explicitly.

Return ONLY in this exact format:

Errors:
- ...

Improvements:
- ...

Best practices:
- ...

Code:
{code}
""".strip()


def _parse_sections(text: str) -> ReviewResult:
    # Simple and robust parsing for the required format.
    # Fallback to whole text in each section if format differs.
    errors_md = improvements_md = best_practices_md = ""

    lowered = text.lower()
    try:
        def find_idx(header: str) -> int:
            return lowered.index(header.lower())

        err_i = find_idx("errors:")
        imp_i = find_idx("improvements:")
        best_i = find_idx("best practices:")

        errors_md = text[err_i:imp_i].strip()
        improvements_md = text[imp_i:best_i].strip()
        best_practices_md = text[best_i:].strip()

        # Remove headers from each chunk for cleaner output
        errors_md = errors_md.split("Errors:", 1)[-1].strip()
        improvements_md = improvements_md.split("Improvements:", 1)[-1].strip()
        best_practices_md = best_practices_md.split("Best practices:", 1)[-1].strip()
    except Exception:
        errors_md = improvements_md = best_practices_md = text.strip()

    return ReviewResult(
        errors_md=errors_md,
        improvements_md=improvements_md,
        best_practices_md=best_practices_md,
    )


def review_code(code: str, language: Optional[str] = None, model: str = "gpt-4o-mini") -> ReviewResult:
    if not code or not code.strip():
        raise ValueError("code must be non-empty")

    client = OpenAI()

    prompt = _build_prompt(code=code, language=language)

    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a careful code reviewer."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )

    text = resp.choices[0].message.content or ""
    return _parse_sections(text)

