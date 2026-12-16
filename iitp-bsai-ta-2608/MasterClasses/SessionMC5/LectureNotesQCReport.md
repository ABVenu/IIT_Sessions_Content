# Lecture Notes QC Report

**File:** `Lecture Notes.md`  
**Session:** Masterclass: RAG Pipeline  
**Folder:** `iitp-bsai-ta-2608/MasterClasses/SessionMC5`

---

## QC Iteration 1

| Criteria | Result |
|---|---|
| Content Coverage | 5/5 |
| Creativity | 4/5 |
| Structural Adherence | 4/5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | False |
| No Previous Session Number References | True |
| No Metadata/internal reference in student notes | True |

### Iteration 1 Notes

- First draft covered course recap, LLM terms, why RAG, embeddings, vector store, pipeline boxes, hit-rate check, FastAPI mental model, takeaways, terminology table.
- Length was **432** lines (under the 480–500 cap, but short of the intended band).
- Indian analogies (campus circular, mess coupons, Patna clerk, UPSC booklet) were present.

### Issues found

- **Presentation:** Opening block had a **4-sentence** paragraph (3-sentence rule).
- **Creativity / coverage depth:** Pipeline was listed as boxes but lacked a **single question walked through every box**, a **full prompt template**, RAG vs fine-tune vs bigger window, and **access filters** on the vector store.
- Numbered lists in the pipeline were not paragraph violations; left as lists.

### Fixes applied before Iteration 2

- Split the opening paragraph.
- Added prompt template with “How the prompt works”, Saturday-library walkthrough, RAG vs alternatives, access-control note, extra table rows.
- Length **485** lines (within 480–500 max).

---

## QC Iteration 2

| Criteria | Result |
|---|---|
| Content Coverage | 5/5 |
| Creativity | 5/5 |
| Structural Adherence | 5/5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | True |
| No Previous Session Number References | True |
| No Metadata/internal reference in student notes | True |

### Iteration 2 Notes

- Starts with `# Masterclass: RAG Pipeline`. Course revision then LLM terminology then RAG. Previous sitting (deploy) named without a session number. Direct headings. Official / simple / example on core terms. Student-faced activities (not “ask students”). Complete tiny cosine demo plus full prompt text. Key Takeaways (5) + terminology table.
- No duration, audience, “lite”, or session numbers.
- Cosine demo uses 2-D toy vectors and states they are not from a real model — no false claim that this is production embedding math.

### Expected result

All coverage / creativity / structural scores are **5**. Logical, presentation, session-number, and metadata checks are **True**.

---

## QC Iteration 3 (examples pass)

| Criteria | Result |
|---|---|
| Content Coverage | 5/5 |
| Creativity | 5/5 |
| Structural Adherence | 5/5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | True |
| No Previous Session Number References | True |
| No Metadata/internal reference in student notes | True |

### Iteration 3 Notes

- Jargon blocks rewritten as **see it** examples: token count vs word count, desk that fits vs 80-page PDF, mess-clerk system/user/completion, zero-shot vs few-shot vs RAG, hallucination vs honest vs grounded.
- **Temperature 0 vs 0.9:** two tables (library hours × 3 runs; fest slogans × 3 runs), rule of thumb, pick-the-temperature activity.
- Extra worked examples: embedding neighbour table, k = 1 / 3 / 20 on the mess fee, chunk overlap cutting `₹20 per` / `day after the 10th`.
- Cosine snippet kept correct and short. Four-sentence paragraphs split. Length ~535 (examples added by request; slightly over the old 500 cap).

---

## QC Iteration 4 (implementation / Part B)

| Criteria | Result |
|---|---|
| Content Coverage | 4/5 |
| Creativity | 5/5 |
| Structural Adherence | 3/5 |
| No Logical Mistakes | False |
| No Presentation Mistakes | False |
| No Previous Session Number References | True |
| No Metadata/internal reference in student notes | True |

### Issues found

- Headings **Part A** / **Part B** violate Direct Headings (no “Part 1 / Section A”).
- Intro listed “two parts” in the same style; takeaways and glossary repeated Part B.
- Implementation used **split snippets** of `rag.py` (not one complete file). Comments missing on most lines. CORS and `load_dotenv` described in prose, not in the FastAPI file.
- `load_dotenv()` with no path fails if Uvicorn is started from `backend/` while `.env` lives in `rag-lab/`.
- Inference example still said **GPT** while the lab uses **Gemini**.
- Previous sitting (deploy) had dropped out of the opening context.
- Key Takeaways last bullets ran over 3 sentences / 5-bullet cap.

### Fixes applied before Iteration 5

- Renamed to **A Simple RAG Application**. Removed all Part A/B labels.
- Restored previous-sitting context without a session number.
- One full `backend/rag.py`, one full `backend/main.py` (CORS + `.env` via `Path`), one full `AskBox.jsx` with error handling. Line comments on statements. `How the code works` after each file.
- GPT → Gemini. Gold-check activity “Predict the JSON”. Glossary rows for Gemini and CORS.
- Takeaways back to 5 bullets with a future-link sentence on Chroma.

---

## QC Iteration 5

| Criteria | Result |
|---|---|
| Content Coverage | 5/5 |
| Creativity | 5/5 |
| Structural Adherence | 5/5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | True |
| No Previous Session Number References | True |
| No Metadata/internal reference in student notes | True |

### Iteration 5 Notes

- Theory (terms, pipeline, hit check) then a runnable handbook bot: `docs/library.md` + `docs/mess.md` → in-memory store → `POST /ask` at temperature 0 → React sources.
- No Part/Section labels, no duration, no session numbers. Connecting sentence between quality check and the app.
- Closing `)` / JSX attribute lines are not each given a trailing comment (noise); every statement and function has a simple English comment.

### Expected result

All coverage / creativity / structural scores are **5**. Logical, presentation, session-number, and metadata checks are **True**.
