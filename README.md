# B-DOCS

Personal knowledge base for computer science concepts (notes, formulas, and diagrams).

## Structure

- `cloud/` — cloud concepts and services (e.g. Amazon S3, hybrid cloud)
- `desing-pattern/` — software design notes (SOLID, design patterns)
- `math/` — math notes (e.g. linear algebra)

## Viewing math notes

The math notes use LaTeX delimiters (`\( ... \)` inline, `\[ ... \]` block) and include SVG diagrams. GitHub's markdown renderer does **not** reliably render these LaTeX expressions, so the repo includes a small KaTeX-based renderer.

To view math notes with properly rendered equations:

```bash
# from the repo root
python3 -m http.server 8000
```

Then open:

- http://localhost:8000/math/render.html?src=linear-algebra.md

The renderer (`math/render.html`) loads the markdown, extracts math before markdown parsing (so backslashes are preserved), and renders equations with [KaTeX](https://katex.org/) using `\( ... \)` / `\[ ... \]` delimiters. Raw LaTeX source is not shown to the reader.
