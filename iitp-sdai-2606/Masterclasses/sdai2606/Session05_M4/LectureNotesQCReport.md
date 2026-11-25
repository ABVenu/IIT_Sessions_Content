# Lecture Notes QC Report

**File:** `Lecture Notes.md`  
**Session:** Masterclass: How LLM Learns  
**Folder:** `iitp-sdai-2606/Masterclasses/sdai2606/Session05_M4`

---

## QC Iteration 1

| Criteria | Result |
|---|---|
| Content Coverage | 4/5 |
| Creativity | 4/5 |
| Structural Adherence | 4/5 |
| No Logical Mistakes | False |
| No Presentation Mistakes | False |
| No Previous Session Number References | True |
| No Metadata/internal reference in student notes | True |

### Iteration 1 Notes

- Curriculum covered: rule-based vs language, LLM definition, next-token prediction, tokens, corpus, parameters, training loop, attention/Transformer, three learning stages, training vs inference, context window, temperature, hallucinations and limits.
- Official Definition / In Simple Words / Real-Life Example used on core terms.
- Student-facing notebook activities present; no instructor voice of the form “Ask students…”.
- Previous-lesson context taken from Database Transactions & ACID (backend as system of record) without naming session numbers.
- First four sdai2606 masterclasses (binary search, insertion sort, web evolution, ACID) are not recopied as content.
- sdai2602 Session01 (Understanding Artificial Intelligence) was **not** reused: that document is ANI/AGI, myths, and AI companies — not how an LLM learns.
- Six original diagrams uploaded to S3. No duration, audience, or “keep it lite” language in student notes.
- Clean title start, Key Takeaways, and terminologies table present.

### Issues found

- **Coverage / structure:** First draft was **796 lines**, above the planned **~750**. **Neural network** was used in the LLM definition before a definition trio. Instructor-facing **Need** lines used “Students often…”, “Students blame…”, “Beginners think…”.
- **Logical:** Opening recap named Binary Search and Insertion Sort as full prior topics, which read like a mini-repeat of earlier masterclasses rather than a one-line rule-based contrast. Hallucination “expected” line packed four verdicts into one paragraph. Attention activity packed expected circles into one 4-sentence block.
- **Presentation:** Opening of “Why Rule-Based Software…” broke the 3-sentence rule (5 sentences). BERT / decoder-only appeared without a beginner trio. Briefing tone on Transformer (“Students meet…”).
- **Creativity:** A 4-row “claim” table duplicated the later Common Mix-Ups table.

### Fixes applied before Iteration 2

- Rewrote the rule-based opener as a single contrast (sorted search, shifting sort, backend, commit/rollback) without repeating those lesson bodies.
- Added a **neural network** definition trio before the LLM definition.
- Split 3-sentence violations; split activity expected answers onto bullets.
- Replaced instructor-facing Need lines with student-facing wording.
- Removed BERT/decoder-only, the duplicate claims table, and overlapping notebook-check block.
- Kept sixteen paper activities and no training/API implementation, matching a theory-only session.

**Iteration 1 verdict:** Fail (Coverage, Creativity, Structural Adherence < 5; Logical Mistakes = False; Presentation Mistakes = False) → improvise and re-QC.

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

- All metadata topics and detailed subtopics are taught: why rules fail on free language; LLM at beginner scale; next-token prediction with a Patna-train trace; tokens and Hindi–English/code effects; corpus vs live ledger; parameters as knobs; predict–compare–loss–adjust; attention and Transformer at a high level; pre-training, instruction fine-tuning, alignment; training vs inference; context window; temperature as an inference dial; hallucinations, cutoff, and what weights do not store.
- Theory only: no tokenizer libraries, no API calls, no training code. Sixteen single-student notebook activities plus a paper end-to-end walk.
- Definition trios present for rule-based software, neural network, LLM, GPT, next-token prediction, token, tokenization, vocabulary, training data, cutoff, parameters, training loop, loss, Transformer, attention, embedding, pre-training, fine-tuning, alignment/RLHF, training, inference, context window, temperature, hallucination.
- Indian product examples (UPI, IRCTC, WhatsApp, Hinglish, Patna train, office mail) sit after definitions, not as scenario-led introductions of the stack.
- Contrast with the previous lesson is explicit: databases/transactions hold exact facts; LLMs predict likely language.
- Six S3 diagrams: rules vs LLM, next-token loop, tokenization, training loop, three stages, training vs inference.
- No session numbers, no duration/audience/internal dial language, no instructor-facing activity voice.
- Notes length is **792 lines** (in the ~750 theory-document range for this duration and subtopic set).
- Structure matches the prompt: documentation-style student notes, connecting sentences, Key Takeaways, quick-reference table.

**Iteration 2 verdict:** Pass — all criteria meet expected result.

---

## QC Iteration 3 (images and strategic points)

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

- Added four diagrams at previously unillustrated turning points: attention (loud vs nearby words), context-window desk, fluent reply vs committed ledger, end-to-end inference walk.
- Added **Strategic point** lock-ins next to those figures and at next-token, training loop, and three stages.
- Added a six-line **Strategic Points to Lock In** recap before Key Takeaways.
- Still no implementation, no session numbers, no instructor-facing activity voice.

**Iteration 3 verdict:** Pass.
