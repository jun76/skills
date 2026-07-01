---
name: extract-domain-knowledge
description: Extract and generalize domain knowledge (glossary, business rules, work procedures, know-how, external references) from the documents in one or more folders, independent of tree structure, and emit it as a single markdown file. When multiple folders are given, generalize at the level of abstraction their common ground implies. Use when asked to extract domain knowledge from folders or turn a folder's contents into a knowledge base.
argument-hint: <folder> [folder...] [--out <dir>]
---

# extract-domain-knowledge

Extracts **domain knowledge** from the documents in existing folders and compiles it into a single markdown file.
The target output is information that a RAG search agent would find useful to hold as prior knowledge, making its exploration more efficient.

## Core principle: independence from tree structure

The output **must not** contain:

- References to file paths, file names, or folder names (e.g. "see `spec.docx` for details on X").
- Descriptions of the tree structure (e.g. "images live under `resources`").
- Any "see document X for details" style pointer into the target tree.

Those are the job of a RAG search tool and are not the deliverable of this skill.
Include only the **knowledge itself**, plus tree-independent general external references (municipal website URLs, statute names, public standard numbers, etc.).

Decision test: "Is this sentence still true and useful if the target folder disappeared?" — if yes it is knowledge, if no exclude it.

## Input

- Arguments: one or more folder paths.
- `--out <dir>`: output directory (defaults to the current directory when omitted).
- If a folder does not exist, report an error and abort.

Execution is stateless. Extract from scratch every time; if an output file already exists, save under a new name (append a sequence number) rather than overwriting.

## Phase 1: Inventory

Run `scripts/inventory.py` on each folder to get a prioritized file list (JSON).

```
python <this skill's directory>/scripts/inventory.py <folder1> <folder2> ... > <working directory>/inventory.json
```

- Read tier 1 (documents: md/txt/docx/xlsx/pptx/pdf, etc.) first, starting with the highest filename score (keywords such as spec, procedure, minutes, handover).
- Read tier 2 (html/csv/eml, etc.) as a supplement when tier 1 yields thin knowledge.
- For tier 3 (source code, config) read only comments, docstrings, and constant definitions. Do not transcribe logic.
- Reading budget guideline: up to roughly 50–100 tier-1 files per folder. For large files prioritize the beginning and table-of-contents-like sections. Read only the opening of files flagged `too_large`.

## Phase 2: Per-folder extraction

Extract knowledge **independently for each folder** and save it to the working directory as `<folder-name>.knowledge.md`.
In environments with a parallel-subagent mechanism you may assign one agent per folder and run them in parallel (optional; sequential execution yields the same result).

Use `scripts/extract_text.py` to turn Office documents and PDFs into text:

```
python <this skill's directory>/scripts/extract_text.py <file1> <file2> ...
```

- These scripts run on the Python 3 standard library alone (PDF additionally uses pypdf if present), so they run in any environment with Python 3.
- If `[PDF-EXTRACTION-UNAVAILABLE]` appears, read the PDF with the agent's own PDF-reading capability (if any), or run `pip install pypdf` and retry.
- For `[LEGACY-FORMAT-UNSUPPORTED]` (.doc/.xls/.ppt), consider converting only when the filename suggests high importance; otherwise skipping is fine.

Categories to extract from each folder:

1. **Terminology and proper nouns**: terms, abbreviations and their expansions, in-house or industry-specific phrasing. Add a one-line meaning to each.
2. **Business rules, constraints, regulations**: norms expressible as "must do X" / "must not do X". Add the basis (statute, standard, established practice) when it can be read off.
3. **Work procedures and workflows**: the flow of routine tasks, at a granularity that shows each step's inputs/outputs and ordering dependencies.
4. **Know-how and pitfalls**: rules of thumb buried in minutes, memos, and handover documents. Phrase as "when X, watch out for Y".
5. **External references**: URLs, statute names, public standards, external organization names. Exclude references into the tree.

Extraction notes:

- Apply the **core principle (independence from tree structure)** starting at this stage. Do not write paths or file names into the notes.
- Distinguish inference from fact. When you fill in something not written in the documents, mark it `(inferred)`.
- Replace personal information such as names and email addresses with roles ("assignee A", "the section chief on the ordering side", etc.).

## Phase 3: Consolidation and generalization

Cross-reference the intermediate files from Phase 2 and compose the final domain knowledge.

**Choosing the abstraction level (multiple folders)**: from the common ground across the folder set, name the smallest domain that encompasses the whole set.
Example: JR West + JR Central → "JR projects" / add Hankyu Railway → "railway business".
Do not ask the user for the abstraction level. The agent judges what the folder set implies.

- **Common knowledge is the core**: express knowledge that appears in all folders (or a majority) in the vocabulary of the chosen abstraction level.
- **Differences are also knowledge**: convert points that differ between folders into generalized cautions such as "X differs by operator, so always confirm it at the start of a project". Keep folder-specific details only as examples, and only when they carry meaning at the chosen abstraction level.
- **Single folder**: this phase is replaced by the agent's own abstraction judgment. Name the domain one level up from the project/organization/task the folder represents, and distinguish the specifics of the individual case from knowledge that can be generalized.

## Phase 4: Verification and output

Before output, **always** self-review and confirm:

- [ ] Not a single reference to a file path, file name, or folder name (grep-equivalent visual check: look for `/`, `\`, and extensions such as `.docx` `.xlsx` `.pdf` `.md`).
- [ ] No "see document X" / "detailed in Y" style pointers into the tree.
- [ ] All external references are tree-independent (URLs, statute names, standard numbers only).
- [ ] Personal information is replaced with role labels.
- [ ] Every statement without an `(inferred)` marker is grounded in the source documents.

If there is a violation, delete or generalize it and rewrite.

**Output format** — a single markdown file. Target a size that fits into a RAG agent's system prompt (guideline: a few thousand to ~10,000 characters), prioritizing density over coverage:

```markdown
# <Domain name> Domain Knowledge

> Generated: YYYY-MM-DD / Source: <N> folders (paths not recorded)

## Overview of this domain
(2–3 paragraphs: the domain's structure, main players, the overall picture of typical work)

## Glossary
| Term | Meaning |

## Business rules and constraints
## Typical work procedures
## Know-how and cautions
## External references
```

**Output location and file name**: `<output directory>/domain-knowledge-<slug>.md`.
`<slug>` is a short ASCII string derived from the domain name (e.g. `railway`, `jr-projects`). If a file of the same name already exists, append a sequence number `-2`, `-3`.

Use the environment's scratchpad / temp area for the working directory, and leave nothing other than the deliverable (the final markdown) in the output directory.

After output, report to the user: the chosen domain name and its basis (the common ground of the folder set), the output file path, the number of files read / skipped, and — if there were important-looking files that could not be extracted (legacy formats, etc.) — that fact.
