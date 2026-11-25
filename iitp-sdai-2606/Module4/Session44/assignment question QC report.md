# Assignment Question QC Report — Session 44

## Per-question QC

| Question number | Type | Remarks |
| --- | --- | --- |
| 1 | MCQ (Easy) | Correct: **B**. Relevancy: Yes — AuthN vs AuthZ on login vs menu update. |
| 2 | MCQ (Easy) | Correct: **C**. Relevancy: Yes — UI hide ≠ API security. |
| 3 | MCQ (Easy) | Correct: **A**. Relevancy: Yes — store password hash, not plain text. |
| 4 | MCQ (Easy) | Correct: **D**. Relevancy: Yes — backend verifies JWT with secret. |
| 5 | MCQ (Moderate) | Correct: **C**. Relevancy: Yes — bare `user_id` is forgeable; JWT needed. |
| 6 | MCQ (Moderate) | Correct: **B**. Relevancy: Yes — rate limit login; 429 on limit. |
| 7 | MSQ (Moderate) | Correct: **A, B, D**. Relevancy: Yes — secret stays server-side; forge risk; secret change. C intentionally wrong. |
| 8 | MSQ (Moderate) | Correct: **A, B, C**. Relevancy: Yes — login JWT, refresh, AI chat as POST. D wrong (GET chat). |
| 9 | MSQ (Hard) | Correct: **A, B**. Relevancy: Yes — valid token + failed RBAC. C, D wrong. |
| 10 | MSQ (Hard) | Correct: **A, C, D**. Relevancy: Yes — tampered JWT, server rate limit, new token after password change. B wrong. |
| Subjective | Applied theory (Medium) | “What will you do if…” Parts A–F; clear concise English; Case A submission (type in answer box); ideal answers + alternatives in Answer Explanation. In syllabus. |

**Correct-option distribution (MCQ):** A, B, C, D used across Q1–Q6 — not predictable by letter length or fixed position.

---

## Overall QC — Objective

| Criterion | Result |
| --- | --- |
| Content Coverage | 5 |
| Creativity | 5 |
| Structural Adherence | 5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | True |

---

## Overall QC — Subjective

| Criterion | Result |
| --- | --- |
| Content Coverage | 5 |
| Creativity | 5 |
| Structural Adherence | 5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | True |

**Notes:** Scope limited to released notes (AuthN/AuthZ, JWT, hashing, RBAC, endpoint planning, rate limiting). No session-reference phrasing. No coding asked (theory planning session). Submission = type in answer box.

**Expected result:** Achieved.
