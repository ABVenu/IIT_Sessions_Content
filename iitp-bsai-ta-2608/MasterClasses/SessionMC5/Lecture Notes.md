# Masterclass: RAG Pipeline

## What You Will Learn in This Session

You already know how to **build** a product: **JavaScript** logic, **HTML/CSS** pages, **React** screens, **FastAPI** APIs, **SQL** tables, **Git**, **Docker**, and a **public deploy**. You have also called an **LLM** from Python and React, and written **system** and **user** prompts.

In the previous sitting you saw why a laptop app is not a product on the internet. Here the gap is similar. An LLM that only “remembers school” cannot quote **this year’s** college handbook unless you put that file on the desk.

Those two worlds are still separate. Your FastAPI app answers from **your** database. A plain LLM answers from **training memory**.

This masterclass joins them. **Retrieval-Augmented Generation (RAG)** is how a model reads *your* PDFs, policies, and notes before it speaks.

You will first learn the terms and the pipeline. Then you will build a small **college handbook bot** with **Python, FastAPI, React, and Google Gemini**: local Markdown files → chunk → embed → retrieve → `POST /ask` → citations in the UI.

In this session, you will:

- Name **tokens**, **context window**, **prompts**, **temperature**, and **hallucination**
- Explain **why RAG exists** when models lack **fresh** or **private** context
- Describe **embeddings** and a **vector store**
- Walk **load → chunk → embed → store → retrieve → prompt → answer**
- Apply **one retrieval hit check**
- Build a small app that **indexes** two handbook files, answers from those files only, and shows **sources**

---
## Quick Revision: What You Already Built in This Course

You do not need new syntax to understand RAG. You need a map of **where data lives** in the products you already write.

- **JavaScript:** variables, loops, functions, arrays, objects. You turn rules into steps the computer can repeat.
- **HTML, CSS, Tailwind, React:** the **frontend**. The user types a question in a box. `useState` holds the text. `fetch` sends it out.
- **FastAPI + Pydantic:** the **backend**. A route receives JSON, validates it, and returns JSON.
- **PostgreSQL (Neon) + ORM:** **persistent** facts: rows you inserted, not rumours.
- **Git and GitHub:** history of *your* code, not of the world’s knowledge.
- **Docker, CI/CD, Render/Railway, AWS idea:** the same app, reachable when your laptop is shut.
- **Cursor / AI as a coding partner:** you already **review** model output. RAG is the same habit for **facts**, not only for code.
- **Gemini API:** Python calls Google Gemini; FastAPI wraps it; React displays the reply; `GEMINI_API_KEY` stays off the frontend.

**Need:** A chatbot that only wraps Gemini will sound fluent and still be **wrong** about *your* hostel mess rules, *your* company leave policy, or *this semester’s* exam circular.
**Logic:** SQL is truth for structured rows. RAG is how you give the model **unstructured** truth (PDFs, Markdown, handbook pages) at **question time**.
**Common doubt:** *"We already fetch from FastAPI. Is that RAG?"* No. Fetching `/students` is **exact** lookup by id or filter. RAG is **meaning-based** lookup: “which paragraphs are *about* this question?”

![SQL lookup is exact by id, an LLM from memory guesses, RAG puts handbook chunks on the desk then answers with a citation](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-01-sql-vs-llm-vs-rag.png)

### Activity: Name Where the Truth Lives

A student asks the campus chatbot: “Is Saturday a working day for the library this week?” Pick the **source of truth**: (a) the LLM’s training, (b) the **library circular PDF** on the college drive, (c) the React `useState` default text.

**Answer: (b).** Training is old and generic. The UI is not a calendar. The circular is the document that should be **retrieved**.

---
## From Your Stack to How an LLM Works

Think of the course as two kitchens.

- **Your app kitchen:** React is the counter. FastAPI is the cook. SQL is the pantry with labelled jars.
- **The LLM kitchen:** the model is a cook who memorised **millions of recipes** years ago, then stands at a counter with a **small chopping board** (the context window).

When a user types in React, `fetch` can hit **your** FastAPI, which can hit **SQL**. That path is exact. When FastAPI instead only forwards the same text to an LLM API, the cook answers from **memory**, not from **your pantry**.

RAG is the missing waiter: **find the right jars (chunks), put them on the board (prompt), then ask the cook to speak only from what is on the board.**

---
## How AI and LLMs Work (The Terms You Need)

### Artificial intelligence, machine learning, and generative AI

- **Official Definition:** **Artificial intelligence (AI)** is software that does tasks that usually need human judgement.
- **In Simple Words:** A trained assistant. Not a person. Not magic.
- **Real-Life Example:** Gmail suggesting “Thanks, I will join.” You can still send the wrong tone. Phone unlocking by face is also AI.

**Machine learning** means the computer learned from **many examples**, not only from `if/else` you typed. Spam filters saw thousands of spam mails; they did not get one `if` for every scammer.

**Generative AI** **writes** new text (or images). A spam filter only **labels**. ChatGPT **writes** the email.

An **LLM** is the chat kind of generative AI. In this course you **call** it. You do not train a new giant model.

### Large language model

- **Official Definition:** A **large language model (LLM)** predicts the **next piece of text**, after reading a huge amount of writing.
- **In Simple Words:** Supercharged phone autocomplete that can also follow instructions.
- **Real-Life Example:** You type “The library closes at”. Your phone might guess “6”. An LLM can finish a whole paragraph — still a **guess**, not a SQL `SELECT`.

Ask “What is student 1022’s fee balance?” SQL answers from **your** Neon row. An LLM without RAG answers like a relative who **heard** something at tea — fluent, not your table.

### Token and tokenisation

- **Official Definition:** A **token** is a brick of text the model reads and writes. **Tokenisation** is the split.
- **In Simple Words:** Not “one word = one brick”. Pieces of words count too.
- **Real-Life Example:** You pay a courier **per carton**, not per “how many English sentences you feel you wrote”.

See one line: `Is the library open on Saturday?`

- Humans count **7 words**.
- The model may count **8–10 tokens** (`Is`, ` the`, ` library`, ` open`, ` on`, ` Saturday`, `?`, maybe extra pieces).
- `PostgreSQL` is often **2–3 tokens**. `cat` is often **1**. Code and names usually cost **more**.

If the API limit is 8,000 tokens and your pasted handbook is 20,000 tokens, the **end of the PDF never reaches the model**. Billing uses the same count.

### Context window

- **Official Definition:** The **context window** is how many tokens of **question + notes + answer** fit in **one** call.
- **In Simple Words:** Size of the exam desk. Papers that fall on the floor are invisible.
- **Real-Life Example:** IRCTC lets you open **one** PNR screen, not every train in India at once.

**Fits on a small desk:** system line + 3 short handbook paragraphs + “Is the library open Saturday?” + a 2-line answer.

**Does not fit:** the 80-page hostel guide + 40 FAQs + last year’s circulars in one paste. The model never “reads the rest later” in that call. RAG’s job is to **choose** the 3 paragraphs.

A bigger desk still does not know **which** pages to lay out, still **costs** more, and still cannot see a private Drive you never sent.

![Context window as a small exam desk — three handbook strips fit, an 80-page hostel guide falls on the floor](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-05-context-window.png)

### Pretraining, parameters, and knowledge cutoff

- **Official Definition:** **Pretraining** is the long school run that sets **parameters** (internal numbers). **Knowledge cutoff** is roughly “last day of that school”.
- **In Simple Words:** The cook finished catering college in the past. Today’s hostel circular was printed **after** that.
- **Real-Life Example:** A 2022 UPSC booklet cannot quote the **2026** notification. Hand over this year’s PDF or the answer is stale.

You do not edit parameters in this course. **Fine-tuning** can change **tone** (“always answer in polite Hindi”). It is a bad way to add next week’s mess rate — RAG adds that PDF **today**.

### Inference

- **Official Definition:** **Inference** is using the **already-trained** model on a new prompt.
- **In Simple Words:** Exam day. Not the years of coaching.
- **Real-Life Example:** Your FastAPI line that calls the **Gemini** chat API is inference. You pay **this** request. You did not “teach Gemini SQL” in that click.

School = pretraining (done by the vendor). Exam = your `POST /ask`. RAG only changes **what papers lie on the exam desk**.

### Prompt, system message, user message, completion

RAG is still a **prompt**. Retrieved pages sit in the middle.

**See one mess-clerk chat (no RAG yet):**

- **System (standing orders):** “You are the hostel mess clerk. Answer in one sentence. If the menu is missing, say you do not know.”
- **User (today’s question):** “What is Sunday dinner?”
- **Completion (the model writes):** “I do not know — no menu was given.” That is the **right** refusal.

**Same user question, now with a page on the desk:**

- **User:** “Menu: Sunday dinner — dal, rice, roti. Question: What is Sunday dinner?”
- **Completion:** “Dal, rice, roti.”

Three ways people fill a prompt:

- **Zero-shot:** only the instruction. “Translate to Hindi: library.” → `पुस्तकालय`
- **Few-shot:** instruction **plus examples**. “water → पानी; train → ट्रेन; library →” so the model copies the **pattern**
- **RAG:** instruction **plus evidence pages**, not made-up examples. “Here is circular page 2… Now answer.”

Few-shot teaches **format**. RAG supplies **facts**.

### Temperature — same question, two settings

- **Official Definition:** **Temperature** controls how adventurous the next-word pick is. Near **0** = safest, most repeatable. **0.7–0.9** = more variety.
- **In Simple Words:** Not a truth switch. A **variety** knob. **0 does not mean correct.** It means “pick the obvious continuation again.”
- **Real-Life Example:** Three office clerks quoting college library hours should sound like **one circular**, not three poets.

**Fact task (use ~0).** Desk text: `Saturdays: 10 am to 4 pm.` Question: `Saturday library timings?`

| Run | Temperature **0** | Temperature **0.9** |
|---|---|---|
| 1 | Saturday timings are 10 am to 4 pm. | On Saturday the library is usually open in the morning; during internals it may stay open longer. |
| 2 | Saturday timings are 10 am to 4 pm. | Come on Saturday — roughly 10 to 4, then chai in the canteen. |
| 3 | Saturday timings are 10 am to 4 pm. | Many colleges keep Saturday till 6 pm; yours might be the same. |

At **0**, all three runs stick to the circular. At **0.9**, run 1 invents **internals**, run 2 adds **canteen chai**, run 3 says **6 pm** — none of that was on the desk. For RAG, that is a product bug that **sounds** helpful.

**Creative task (0.9 is fine).** Question: `Write one slogan for our college tech fest.` No handbook. No fees.

| Run | Temperature **0** | Temperature **0.9** |
|---|---|---|
| 1 | Come to our college tech fest. Learn and enjoy. | Canteen chai, CS lab, and a 2 am hackathon. |
| 2 | Come to our college tech fest. Learn and enjoy. | Build in the hostel. Demo in the auditorium. |
| 3 | Come to our college tech fest. Learn and enjoy. | College Wi-Fi vs your Jio hotspot — who wins the fest? |

Here variety is the **point**. Slogans may differ. Library fine and mess fee must not.

**Rule of thumb:** handbook / fees / medical / legal / RAG → **0 to 0.2**. Stories, slogans, brainstorm → **0.7 to 0.9**. If two students must see the **same fee**, do not use 0.9.

![Temperature 0 repeats Saturday 10 am to 4 pm; temperature 0.9 invents internals, canteen chai, and 6 pm](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-06-temperature.png)

### Activity: Pick the Temperature

You ship a college bot. Screen A: “Late fee for a mess card?” Screen B: “Three funny names for the coding club.” Choose **0** or **0.9** for each.

**Answer:** A → **0** (or 0.1). B → **0.9**. Mixing them is how a fee becomes “around fifty rupees, give or take.”

### Hallucination

- **Official Definition:** A **hallucination** is fluent text that is **not** in the real world or **not** on the desk.
- **In Simple Words:** A confident story. Sounds like a handbook line. Was invented.
- **Real-Life Example:**

Question: `Late fee for a hostel mess card?` Nothing attached.

- **Hallucination:** “Clause 4.2: ₹50 per day after the 5th.” The PDF has no Clause 4.2. Real circular: ₹20 after the 10th.
- **Honest (no RAG, good system prompt):** “I do not have your hostel circular, so I cannot state the fee.”
- **Grounded RAG:** desk has the circular → “₹20 per day after the 10th [1].”

RAG **lowers** the chance of the first answer. It does **not** make lying impossible — the model can still ignore the page or mix two PDFs. Check **which pages** arrived, not only how nice the paragraph sounds.

![Hallucination invents Clause 4.2, honest refusal says the circular is missing, grounded RAG cites Rs 20 after the 10th](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-07-hallucination-grounded.png)

### Grounding

- **Official Definition:** **Grounding** means the answer is tied to **evidence** (retrieved pages, or a SQL row).
- **In Simple Words:** “Show me the page” or “show me the row.”
- **Real-Life Example:** A bank clerk points at the **printed circular**, not at “I think last year it was 4%.”

SQL grounds **numbers in tables** (fee balance of student 1022). RAG grounds **sentences in PDFs** (how the late-fee **rule** is worded). Use both; they are not rivals.

---
## Why a Bare LLM Is Not Enough

### The model does not have your private context

College handbooks, HR policies, sprint docs, and customer emails were **never** in pretraining (and must not be dumped into public training).

Your FastAPI already keeps secrets in **environment variables**. Private PDFs are the same class of data: **yours**, not the model vendor’s.

### The model is not fresh

Even a public fact can be new: this week’s UPI outage note, this semester’s timetable, today’s IRCTC rule change.

### The model is not a search engine of *your* files

Keyword search (`Ctrl+F`) needs the **same words**. Students ask “Can I bring a guest to the mess on Sunday?” while the PDF says “Visitor meal coupons — weekends.” **Meaning** matches. Exact string may not.

### What goes wrong in a product without RAG

- The campus bot invents a **grace period** for library books.
- The HR bot quotes a **salary** clause from a random internet blog, not from *your* appointment letter.
- The support bot invents an API method you never shipped (you already learned to **run** code; RAG must **cite** docs the same way).

### Activity: Spot the Failure Mode

Prompt: “What is the late fee for a hostel mess card?” The model answers “₹50 per day after the 5th.” No PDF was attached. The real circular says ₹20 after the 10th.

Name the failure: (a) React state bug, (b) **ungrounded generation / hallucination**, (c) Docker image too large.

**Answer: (b).** Fluency without the circular.

---
## What RAG Is

- **Official Definition:** **Retrieval-Augmented Generation (RAG)** is a pattern: **retrieve** relevant text from an external store, **augment** the LLM prompt with that text, then **generate** an answer (usually with instructions to stay inside that text).
- **In Simple Words:** Open-book exam. First find the pages. Then write. Do not write from memory if the pages are silent.
- **Real-Life Example:** A Patna district office clerk does not recite every scheme. They **pull the relevant file**, keep it on the desk, and answer while looking at it.

RAG is **not** a single Python library. LangChain, LlamaIndex, or “raw” FastAPI + an embeddings API are **implementations**. The **jobs** stay the same.

RAG is **not** replacing SQL. If the question is “balance of account 1022”, query the **table**. If the question is “explain our refund policy in simple Hindi”, retrieve **policy chunks**.

---
## Embeddings in Plain Words

To retrieve by **meaning**, you need a number picture of each paragraph.

- **Official Definition:** An **embedding** is a list of numbers (a **vector**) produced by an **embedding model**, placed so that **similar meanings** lie **near** each other in that space.
- **In Simple Words:** A GPS pin for a sentence. Nearby pins ≈ nearby meaning.
- **Real-Life Example:** In a supermarket, “atta” and “maida” sit in the same aisle. “Mobile recharge” is in another aisle. Embeddings invent aisles for **ideas**, not for floor plans.

You do **not** invent these numbers by hand. An embeddings API returns a long list (hundreds of numbers). You never read it like English.

**See neighbours (meaning, not matching letters):**

| Text A | Text B | Same aisle? |
|---|---|---|
| guest meal on Sunday | visitor coupon — weekends | **Yes** — same hostel situation |
| library Saturday hours | weekend reading-room timetable | **Yes** |
| library Saturday hours | Sunday lunch is dal fry | **No** — different office |

The computer only sees pins. “Guest” and “visitor” become **near** pins even when `Ctrl+F` fails.

**Need:** Computers compare numbers cheaply. They do not “feel” cousins until both texts become nearby pins.
**Logic:** Embed the **chunks** once (index time). Embed the **question** at query time. Compare.
**Common doubt:** *"Is an embedding a summary in English?"* No. It is not a sentence you can read. It is a **coordinate**.
**Common doubt:** *"Can I embed with the chat model?"* Use a model **meant** for embeddings. Chat models generate tokens. Embedding models output a vector. Mixing them is a frequent beginner bug.

### Similarity (the only comparison you need today)

- **Official Definition:** **Cosine similarity** scores how aligned two number-lists are. Near **1** = cousins. Near **0** = strangers.
- **In Simple Words:** Two arrows. Same direction → same aisle.
- **Real-Life Example:** Already in the table above: Saturday hours vs weekend timetable (high), vs dal fry (low).

You do not need the formula. You need the **habit**: keep the **nearest** few chunks.

```python
# Toy pins — real embeddings have hundreds of numbers
import math  # square root for vector length

def cosine(a, b):
    # Score how aligned two 2-number pins are
    dot = a[0] * b[0] + a[1] * b[1]  # overlap of matching positions
    na = math.sqrt(a[0] ** 2 + a[1] ** 2)  # length of pin a
    nb = math.sqrt(b[0] ** 2 + b[1] ** 2)  # length of pin b
    return dot / (na * nb)  # near 1 = cousins, near 0 = strangers

library_hours = [0.9, 0.1]  # pretend pin for "Library open 10–4 on Saturday"
mess_menu = [0.1, 0.9]  # pretend pin for "Sunday lunch is dal, rice, roti"
question = [0.85, 0.2]  # pretend pin for "Is the library open this weekend?"

print(cosine(question, library_hours))  # nearer 1 — keep this chunk
print(cosine(question, mess_menu))  # nearer 0 — drop this chunk
```

**How the code works**

- `cosine` scores two pins. Near **1** means the same aisle.
- The question pin sits closer to library hours than to dal fry.
- A real pipeline repeats this for many chunks and keeps **top k**.

![Embeddings as nearby pins for similar meaning, stored with source and page in a vector store, query pin finds the nearest chunks](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-03-embeddings-vector-store.png)

### Activity: Rank the Neighbours

Question: “Can a parent visit the hostel on Sunday?”  
Chunks: (1) “Visitor hours: Sundays 4 pm to 6 pm at the gate.” (2) “Mess serves egg on Wednesday.” (3) “Exam form last date is 12 December.”

Which chunk should rank **first**? **Answer: (1).** Same **situation**, even if the question said “parent” and the PDF said “visitor”.

---
## What a Vector Store Is For

- **Official Definition:** A **vector store** (vector database) stores **embeddings** plus **metadata** (source file, page, chunk id) and answers **nearest-neighbour** queries: “return the k closest vectors to this query vector.”
- **In Simple Words:** A library index that is sorted by **meaning**, not only by title.
- **Real-Life Example:** A college library’s subject catalogue. You do not walk every shelf. You ask the catalogue for “nearby” books, then open those.

**Need:** Comparing the question to **every** chunk by brute force is fine for a **class demo** (a few dozen paragraphs). Products use a vector store so search stays fast as PDFs grow.
**Logic:** The store does **not** understand Hindi or English. It stores **floats** and metadata. You still own **chunking** and **access control**.
**Common doubt:** *"Is this the same as PostgreSQL?"* Postgres can **gain** a vector extension (`pgvector`). Conceptually you still have two jobs: **SQL rows** for exact data, **vectors** for meaning search. Beginner tools you will hear: **Chroma**, **FAISS**, **Pinecone**, **pgvector**. The **job** matters more than the logo.

If the vector store vanished, you would re-embed and re-scan all documents on **every** question, slowly, and you would lose a stable **id** for citations.

**Access:** retrieve only chunks the logged-in user is allowed to see. A student chatbot must not pull another student’s offer letter because the vectors were “nearby”. Metadata and filters are part of the store’s job, not an extra hobby.

---
## Minimal RAG Pipeline End to End

Keep this sequence in your head. Libraries only wrap these boxes.

![Minimal RAG pipeline — index time load chunk embed store, query time retrieve prompt answer](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-02-rag-pipeline.png)

### Index time (do this when documents change)

1. **Load** — read files (PDF, Markdown, handbook pages, FAQ).
2. **Chunk** — split into overlapping passages that fit the context window.
3. **Embed** — turn each chunk into a vector.
4. **Store** — save vector + text + metadata (`source`, `page`) in the vector store.

### Query time (do this on every user question)

5. **Embed the question** with the **same** embedding model.
6. **Retrieve** top **k** nearest chunks (k is often 3–8 for a first pipeline).
7. **Augment / prompt** — system rules + numbered chunks + the question.
8. **Generate** — LLM writes the answer. For fees and hours use **temperature 0** (see the tables above). Ask for **citations**.
9. **Return** — answer **and** sources to React, the same way FastAPI already returns JSON.

This is the same **request path** habit you used for CRUD: UI → API → store → API → UI. The store is now **vectors + text**, not only SQL rows.

### Load

- **Official Definition:** **Loading** is reading raw documents into memory as text (plus metadata).
- **In Simple Words:** Photocopy the files into a form the program can split.
- **Real-Life Example:** Scanning the printed hostel guide so it is not locked in a cupboard.

**Need:** Garbage in, garbage out. A scanned PDF with broken columns will retrieve nonsense.
**Logic:** Keep `source` and `page` from the first step or you cannot cite later.

### Chunk (split)

- **Official Definition:** **Chunking** splits a document into smaller passages, often with **overlap**, so each unit is embeddable and prompt-sized.
- **In Simple Words:** You do not put the whole novel on the desk. You put **paragraphs**. Overlap is a little repeated glue so a sentence is not cut in half.
- **Real-Life Example:** Photocopying a chapter as overlapping pages so the last line of page 4 also appears at the top of page 5.

**Need:** One embedding of a 80-page PDF blurs every topic into one pin. The library pin would sit in the middle of the campus and match nothing well.
**Logic:** Too huge → mixed meaning. Too tiny → no complete rule. Start with **paragraph / heading** aware splits when you can; fixed size is a blunt beginner default.
**Common doubt:** *"Why overlap?"* See this cut: chunk 7 ends `late fee is ₹20 per` and chunk 8 starts `day after the 10th.` Neither chunk has the full rule. Overlap copies the glue so one chunk still says `late fee is ₹20 per day after the 10th.`

### Embed and store

Use **one** embedding model for chunks **and** questions. If you embed documents with model A and questions with model B, the map uses two different GPS systems. Neighbours become meaningless.

Re-embed when the **file** changes. Stale vectors are last year’s circular still winning Saturday’s question.

### Retrieve

- **Official Definition:** **Retrieval** returns the **top k** chunks with highest similarity to the query embedding (sometimes combined with keyword search — **hybrid** — later).
- **In Simple Words:** Pick the few photocopies that belong on the desk.
- **Real-Life Example:** The clerk pulls three files, not the entire almirah.

**See k on the mess-fee question.** True line lives only in chunk C: `Mess card late fee: ₹20 per day after the 10th.`

- **k = 1** and the nearest pin is weekday library hours → fee chunk **never reaches** the desk → model invents ₹50.
- **k = 3** → library hours, mess fee, sports room. Fee is on the desk. Good default for a first bot.
- **k = 20** → 20 photocopies, including last year’s fee and a random blog. Desk overflows. The model may quote the **wrong year** in the middle of the pile. You also **pay** for all those tokens.

![Retrieval quality — k equals 1 misses the fee chunk, k equals 3 puts the mess circular on the desk, k equals 20 overflows with extra token cost](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-04-retrieve-k.png)

### Prompt and answer

A professional RAG prompt is boring on purpose.

- System: role, language, **answer only from context**, **admit gaps**, cite chunk numbers.
- Context: `[1] ... [2] ...` with source and page.
- User: the actual question.

Then the LLM **generates**. FastAPI should return the answer **and** sources so React can show **footnotes**, not only a paragraph.

A first prompt can look like this (text, not a special language):

```text
# System role: standing orders for every question
You are a campus handbook assistant.
Use ONLY the context passages below.
If the context is not enough, say you do not know. Do not invent clauses or fees.
Cite passage numbers like [1] next to each fact.

# Context: retrieved chunks land here at query time
[1] (hostel_guide.pdf, p.4) Visitor hours: Sundays 4 pm to 6 pm at the main gate. Guests must sign the register.
[2] (hostel_guide.pdf, p.7) Mess guest coupons: weekends, one coupon per resident, buy before 11 am.

# User: the live question from React
Can a parent visit the hostel on Sunday?
```

**How the prompt works**

- The **system** lines stop the model from filling gaps with training memory.
- Numbered **context** is the desk. Metadata makes citations possible in the UI.
- The **user** line is only the question. You do not mix secret keys into this text.

![RAG prompt stack — system rules, numbered context passages, user question, then an answer with citation](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-08-prompt-stack.png)

### Walkthrough: one question through every box

Document on disk: `library_circular_dec2026.pdf`.  
User question from React: “Is the library open on Saturday, and until when?”

1. **Load** — extract text. Page 2 contains “Saturdays: 10:00 a.m. to 4:00 p.m. Closed on public holidays.”
2. **Chunk** — that paragraph becomes chunk `lib-12` with metadata `{source: library_circular_dec2026.pdf, page: 2}`. Nearby chunks cover weekday hours and holiday lists.
3. **Embed + store** — `lib-12` becomes a vector in the store, once, when the PDF is added.
4. **Embed question** — the Saturday question becomes a vector with the **same** embedding model.
5. **Retrieve k=3** — expect `lib-12` (Saturday hours) near the top; weekday hours may come second because they also mention “library” and “open”.
6. **Prompt** — system rules + `[1] Saturdays 10–4...` + the question.
7. **Generate** — “Yes. Saturday hours are 10:00 a.m. to 4:00 p.m. [1].”
8. **Quality check** — gold fact was in `[1]` → **hit**. If only weekday chunks returned → **miss**, fix index before arguing with the prompt.

**Need:** This walkthrough is the whole product. Libraries only hide the arrows.
**Logic:** If step 5 is wrong, step 7 will still write a sentence. That sentence is the bug.
**Common doubt:** *"Can I skip chunk ids?"* Then React cannot show a page, and you cannot debug which photocopy sat on the desk.

Paste-the-whole-Drive (huge window) still cannot **choose** the page and still misses private files. Fine-tuning changes **tone**, not next week’s circular. **RAG:** swap the PDF, re-embed, answers change **today**.

### End-to-end use cases (same pipeline, different files)

- **Campus handbook bot:** load circulars → answer “library Sunday hours” with page cites.
- **HR / offer-letter helper:** private policies; never send the whole Drive to a public chat box as the only “memory”.
- **Product docs for your FastAPI:** retrieve from **your** README and OpenAPI notes so the bot does not invent routes.
- **Support FAQ:** retrieve from the latest refund PDF, not from a 2021 blog the model memorised.

### Activity: Order the Boxes

Unscramble: generate, embed question, chunk, load, store vectors, retrieve, build prompt, embed chunks.

**Answer:** load → chunk → embed chunks → store → (user question) → embed question → retrieve → build prompt → generate.

---
## One Basic Retrieval Quality Check

Do not start with a 50-metric research dashboard. Start with a check a human can do on paper.

- **Official Definition:** A **retrieval quality check** asks whether the **retrieved chunks** actually contain the facts needed for a gold question, **before** you judge the LLM’s wording.
- **In Simple Words:** If the wrong photocopies are on the desk, a genius clerk still fails. Check the desk first.
- **Real-Life Example:** You asked about **mess guest policy**. The top chunks are **exam form dates**. Stop. Do not “prompt-engineer” the essay yet. **Fix retrieval.**

### The check (high level)

1. Write **5–10** real questions and the **correct short answer** from a known paragraph (your **gold** set).
2. Run **only retrieval** (no LLM, or ignore the LLM).
3. For each question, look at top **k** chunks.
4. Mark **hit** if at least one chunk **contains** the fact. Mark **miss** if not.
5. **Hit rate** = hits / questions. This is a beginner stand-in for **recall@k**.

If hit rate is poor:

- Chunks cut the rule in half → change **chunk size / overlap**.
- Question words differ from PDF words → that is why embeddings exist; if still failing, add **synonyms** in an FAQ chunk or later **hybrid** keyword+vector.
- Wrong file in the index → **load** the right PDF.
- Stale index → re-embed.
- k = 0 or k too small → increase k **a little**, then re-check the desk.

Only after hits look decent do you read the **generated** answer for **faithfulness** (does it stay inside the chunks?) and **refusals** (does it say “I do not know” when chunks are silent?).

**Need:** Teams polish the prompt for days while retrieval is empty. The model then **hallucinates** to be helpful.
**Logic:** RAG quality is **two** exams: librarian (retrieval) then writer (generation).
**Common doubt:** *"The answer sounded nice, so RAG works."* Sound is not a metric. **Hit** on the gold paragraph is.

### Activity: Hit or Miss

Gold question: “What time does the library close on Saturday?” Gold fact in PDF: “Saturdays 10 a.m.–4 p.m.”  
Retrieved top-3: (1) weekday 9–8, (2) mess menu, (3) sports room rules. No Saturday line.

**Miss.** Do not ship. Fix chunks or the file list. A beautiful LLM sentence that says “6 p.m.” is still a product bug.

The map above is the product. The next pages put the **same boxes** into files you can run: two college circulars, Gemini embeddings, FastAPI, and React.

---
## A Simple RAG Application

You will build a **college handbook bot**. A student types a question in React. FastAPI retrieves from **your** `docs/` files. Gemini answers **only** from those chunks and returns citations.

This app does **not** need LangChain or a hosted vector database. It also does not include PDF OCR, login, hybrid search, re-rankers, or deploy. Those are the same boxes with more plumbing.

- **Official Definition:** An **end-to-end RAG app** indexes documents once, then on each question retrieves top-k chunks, prompts an LLM, and returns an answer plus sources.
- **In Simple Words:** A clerk with a small almirah of *your* circulars, not the whole internet.
- **Real-Life Example:** The college office answers “Saturday library timings?” from `library.md`, not from a relative’s guess.

**Need:** Theory without a running `/ask` is only a story. Students must see **10 am to 4 pm** come from `library.md`.
**Logic:** Gemini chat and Gemini embeddings are two **different** models. The Python list is the vector store.
**Common doubt:** *"Do I put the API key in React?"* For a **shipped product**, no — keep the key on the server. For the **laptop demo** in `rag-lab/`, the instructor pastes the Gemini key on the React screen so they can run without a committed `.env`.

A complete demo lives in the `rag-lab/` folder next to these notes. Start FastAPI on port 8000, start Vite on port 5173, paste the key, ask “Saturday library timings?”. See `rag-lab/README.md`.

Install once (from the `rag-lab` folder, after you create a virtual environment):

```bash
pip install google-genai fastapi uvicorn pydantic python-dotenv
```

**Project layout**

```text
rag-lab/
  .env
  docs/library.md
  docs/mess.md
  backend/rag.py
  backend/main.py
  frontend/AskBox.jsx
```

![rag-lab folders — .env with GEMINI_API_KEY, docs with library.md and mess.md, backend rag.py and main.py, frontend AskBox.jsx](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-09-rag-lab-folders.png)

### Handbook files on disk

Download the two circulars and save them as `docs/library.md` and `docs/mess.md`:

- [library.md](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/library.md)
- [mess.md](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/mess.md)

The same text is shown below so you can also copy-paste.

`.env` (never commit this file, never paste it into React):

```text
GEMINI_API_KEY=your_key_here
```

`docs/library.md`:

```markdown
# College library circular

Weekdays: 9 am to 8 pm.
Saturdays: 10 am to 4 pm.
Closed on public holidays.
Late return: Rs 5 per day after the due date.
```

`docs/mess.md`:

```markdown
# Hostel mess circular

Visitor hours: Sundays 4 pm to 6 pm at the main gate. Guests must sign the register.
Mess card late fee: Rs 20 per day after the 10th.
Guest coupons: weekends, one coupon per resident, buy before 11 am.
```

**Need:** Retrieval cannot find a rule that is not in `docs/`.
**Logic:** These two files are the pantry. Gemini is not.
**Common doubt:** *"Can I paste the whole internet?"* No. This product is **your** circulars.

### Full `backend/rag.py`

This one file is **load → chunk → embed → store → retrieve**. Keep it together. Run index time **once** at startup, not on every question.

```python
# backend/rag.py — index and retrieval for the college handbook bot
from pathlib import Path  # find the docs folder on disk
import math  # square root for cosine length
import os  # read GEMINI_API_KEY
from dotenv import load_dotenv  # load .env into environment variables
from google import genai  # official Gemini client

load_dotenv(Path(__file__).resolve().parent.parent / ".env")  # rag-lab/.env even if you start Uvicorn from backend/

DOCS = Path(__file__).resolve().parent.parent / "docs"  # rag-lab/docs next to backend/
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])  # one client for embeddings
EMBED_MODEL = "text-embedding-004"  # embedding model — never use the chat model here


def load_docs():  # Load all Markdown circulars
    # Read every Markdown circular as plain text plus a file name
    pages = []  # pantry list: {source, text}
    for path in sorted(DOCS.glob("*.md")):  # library.md then mess.md
        pages.append(
            {
                "source": path.name,  # citation name in React
                "text": path.read_text(encoding="utf-8"),  # full file
            }
        )
    return pages  # empty list means the docs path is wrong


def chunk_text(text, source, size=180, overlap=40):  # Split one file
    # Split one circular into overlapping desk-sized strips
    chunks = []  # output strips
    start = 0  # character index
    n = 0  # counter for stable ids
    while start < len(text):  # walk through the file
        piece = text[start : start + size].strip()  # one photocopy page
        if piece:  # skip empty leftover
            n += 1  # next id
            chunks.append(
                {
                    "id": f"{source}-{n}",  # React list key
                    "source": source,  # which circular
                    "text": piece,  # words that may land on the desk
                }
            )
        start += size - overlap  # step forward but keep glue for fees
    return chunks  # strips for this one file


def build_chunks():  # Load all docs and chunk them
    # Combine every file's strips
    all_chunks = []  # combined list
    for page in load_docs():  # each Markdown file
        all_chunks.extend(chunk_text(page["text"], page["source"]))  # append strips
    return all_chunks  # print len(...) once; 0 means docs/ is missing


def embed(text):  # One Gemini coordinate list for one string
    # Call the embedding model, not the chat model
    result = client.models.embed_content(model=EMBED_MODEL, contents=text)  # API call
    return result.embeddings[0].values  # list of floats — not English


def cosine(a, b):  # Near 1 = cousins
    # Same idea as the toy pins earlier
    dot = sum(x * y for x, y in zip(a, b))  # overlap
    na = math.sqrt(sum(x * x for x in a))  # length of a
    nb = math.sqrt(sum(y * y for y in b))  # length of b
    if na == 0 or nb == 0:  # never divide by zero
        return 0.0  # treat empty vectors as unrelated
    return dot / (na * nb)  # ranking score


def index_chunks(chunks):  # Index time
    # Attach a vector to each chunk once
    store = []  # in-memory vector store
    for ch in chunks:  # every strip
        store.append({**ch, "vector": embed(ch["text"])})  # same embedding model
    return store  # Python list is enough for two circulars


def retrieve(store, question, k=3):  # Query time nearest k
    # Embed the question with THE SAME model, keep nearest k
    qv = embed(question)  # question pin
    ranked = sorted(store, key=lambda ch: cosine(qv, ch["vector"]), reverse=True)  # high first
    return ranked[:k]  # three photocopies on the desk
```

**How the code works**

- `load_docs` is **Load**. Only files in `docs/` exist for the bot.
- `chunk_text` is **Chunk**. `size` and `overlap` are the photocopier settings from the theory above.
- `embed` + `index_chunks` is **index time**. Call this once when the server starts.
- `retrieve` is **query time**. `k=3` is the desk size you already practised.
- `id` and `source` are **metadata**. React will show them as citations.

**Need:** Two GPS systems (chat model vs embedding model) scramble neighbours.
**Logic:** A Python list is a real vector store for this size. Chroma later does the same job faster.
**Common doubt:** *"Why not embed on every question for every file?"* That re-pays embedding cost and is slow. Index once.

### Full `backend/main.py`

Temperature **0**. Answer only from context. Return sources. Allow the Vite app to call this API.

```python
# backend/main.py — FastAPI query-time route
import os  # environment variables
from pathlib import Path  # locate rag-lab/.env
from dotenv import load_dotenv  # load .env before Gemini
from fastapi import FastAPI  # HTTP API
from fastapi.middleware.cors import CORSMiddleware  # allow the React dev server
from pydantic import BaseModel  # validate JSON body
from google import genai  # Gemini chat client
from google.genai import types  # temperature and system instruction
from rag import build_chunks, index_chunks, retrieve  # pipeline from rag.py

load_dotenv(Path(__file__).resolve().parent.parent / ".env")  # rag-lab/.env even if cwd is backend/

app = FastAPI()  # the backend process
app.add_middleware(
    CORSMiddleware,  # browser security: React is a different origin
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],  # Vite default
    allow_methods=["*"],  # POST /ask
    allow_headers=["*"],  # Content-Type
)

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])  # chat calls
CHAT_MODEL = "gemini-2.0-flash"  # generation model — not the embedding model
STORE = index_chunks(build_chunks())  # index time at process start


class AskIn(BaseModel):  # Body: { "question": "..." }
    # Pydantic model for POST /ask
    question: str  # required string


@app.post("/ask")  # query-time HTTP route
def ask(body: AskIn):  # retrieve, prompt, generate, return JSON
    # Query time: retrieve → prompt → generate → JSON
    hits = retrieve(STORE, body.question, k=3)  # three nearest chunks
    context = "\n\n".join(
        f"[{i}] ({h['source']}) {h['text']}" for i, h in enumerate(hits, start=1)
    )  # numbered desk for Gemini
    out = client.models.generate_content(
        model=CHAT_MODEL,  # flash for the written answer
        contents=f"Context:\n{context}\n\nQuestion: {body.question}",  # evidence then question
        config=types.GenerateContentConfig(
            temperature=0,  # fees and hours must not wander
            system_instruction=(
                "You are a college handbook clerk. "
                "Use ONLY the context. If the context is silent, say you do not know. "
                "Cite passage numbers like [1]. Do not invent fees."
            ),  # standing orders
        ),
    )
    return {
        "answer": out.text,  # paragraph for the UI
        "sources": [
            {"id": h["id"], "source": h["source"], "text": h["text"]} for h in hits
        ],  # desk shown under the paragraph
    }
```

**How the code works**

- `STORE = index_chunks(...)` runs **once** when Uvicorn starts.
- `POST /ask` never re-reads the whole Drive. It only embeds the **question**.
- `temperature=0` is the library-hours table you already saw.
- CORS is wiring so `fetch` from Vite is allowed. It is not RAG.

From the `backend/` folder:

```bash
uvicorn main:app --reload
```

Test:

```bash
curl -s http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"Saturday library timings?"}'
```

You want **10 am to 4 pm** and a source named `library.md`. If you see 6 pm, check **temperature**, **context**, and **hit**.

![POST /ask path — React AskBox to FastAPI to retrieve k=3 to Gemini temperature 0 to JSON answer with library.md source; key stays in .env](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-10-ask-request-path.png)

### Activity: Predict the JSON

Before you run curl, write the **source file name** you expect for `"Mess card late fee?"`. Then run the request (or read `docs/mess.md`).

**Answer:** `mess.md`, and the chunk must contain **Rs 20 per day after the 10th**. If the source is `library.md`, retrieval missed.

### Full `frontend/AskBox.jsx`

Use the same `fetch` pattern as your earlier API work. Keys stay off this file. Gemini is called only from FastAPI.

```jsx
// frontend/AskBox.jsx — question box for the college handbook bot
import { useState } from "react"; // React state hook

export default function AskBox() {
  const [question, setQuestion] = useState(""); // text in the input
  const [answer, setAnswer] = useState(""); // Gemini paragraph
  const [sources, setSources] = useState([]); // retrieved chunks
  const [loading, setLoading] = useState(false); // disable the button while waiting
  const [error, setError] = useState(""); // show a failed fetch

  async function onAsk(e) {
    e.preventDefault(); // do not reload the page
    setLoading(true); // show Retrieving…
    setError(""); // clear last error
    try {
      const res = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST", // FastAPI route
        headers: { "Content-Type": "application/json" }, // JSON body
        body: JSON.stringify({ question }), // user line only — no API key
      });
      if (!res.ok) {
        throw new Error("Ask failed"); // 4xx/5xx
      }
      const data = await res.json(); // { answer, sources }
      setAnswer(data.answer); // paragraph
      setSources(data.sources || []); // desk
    } catch (err) {
      setError("Could not reach /ask. Is Uvicorn running?"); // CORS or server down
      setAnswer(""); // do not keep a stale paragraph
      setSources([]); // do not keep a stale desk
    }
    setLoading(false); // button works again
  }

  return (
    <form onSubmit={onAsk}>
      {/* form submits to onAsk */}
      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask the college handbook"
      />
      <button type="submit" disabled={loading}>
        {loading ? "Retrieving…" : "Ask"}
      </button>
      {error && <p>{error}</p>}
      {answer && <p>{answer}</p>}
      <ul>
        {sources.map((s) => (
          <li key={s.id}>
            <strong>{s.source}</strong>: {s.text}
          </li>
        ))}
      </ul>
    </form>
  );
}
```

**How the code works**

- The input is the **user** line. FastAPI adds **system** + **context**.
- The list is the **desk**. If the desk is wrong, do not argue with the paragraph.
- There is **no** `GEMINI_API_KEY` in this file.

Drop `AskBox` into the Vite React app you already have. If the browser still blocks, confirm the Vite origin is in `allow_origins`.

### Gold check on this app

| Question | Gold fact | Hit if top-3 contains |
|---|---|---|
| Saturday library timings? | 10 am to 4 pm | that line from `library.md` |
| Mess card late fee? | Rs 20 per day after the 10th | that line from `mess.md` |
| Can a parent visit on Sunday? | 4 pm to 6 pm at the main gate | visitor hours from `mess.md` |

Ignore how pretty the sentence is. **Hit or miss** on the chunk. If miss: print retrieved `id`s, then fix chunk size or the file — not the wording of the system prompt.

![React screen shows Saturday 10 am to 4 pm with library.md citation; gold check marks HIT when the chunk contains the fact, MISS when top-3 is only the mess menu](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/iitp-bsai-ta-2608/masterclasses/sessionmc5/sessionmc5-11-citations-gold-check.png)

The app is complete when `/ask` returns a cited answer for those three questions, Gemini temperature is **0**, `GEMINI_API_KEY` lives only in `.env`, and React shows **sources**.

---
## Key Takeaways

- The course already taught you **exact** data paths (React → FastAPI → SQL). An LLM guesses the next brick of text. Use **temperature 0** for fees and hours; use **0.9** only for slogans.
- **RAG** is open-book answering: **retrieve** your chunks, **augment** the prompt, **generate** with orders to stay inside the evidence.
- **Embeddings** pin meaning as numbers. A **vector store** finds **nearest** pins and keeps **metadata** for citations.
- The pipeline is **load → chunk → embed → store** at index time, then **embed question → retrieve → prompt → answer** at query time. Use the **same** embedding model on both sides.
- Check **retrieval hit rate** on a tiny gold set, then ship the same boxes in FastAPI and React (`docs/`, **k = 3**, **temperature 0**, citations). Upcoming work can swap the in-memory list for Chroma; the jobs stay the same.

---
## Important Commands, Libraries, Terminologies used

| Term | Meaning in this session |
|---|---|
| **LLM** | Model that predicts the next **token**; fluent, not a database |
| **Token / tokenisation** | Bricks of text the model reads and writes |
| **Context window** | Max tokens of prompt + completion in one call |
| **Pretraining / parameters** | School run / numbers learned in that run |
| **Knowledge cutoff** | Last date training could have seen |
| **Inference** | Using the trained model on a new prompt (your API call) |
| **System / user prompt** | Standing orders / this question (plus context in RAG) |
| **Temperature 0 vs 0.9** | Repeat the circular vs invent canteen chai / 6 pm / internals |
| **Hallucination** | Fluent ungrounded text |
| **Grounding** | Tying answers to evidence |
| **RAG** | Retrieve → put evidence in prompt → generate |
| **Embedding / vector** | Number list for meaning; nearby ≈ similar |
| **Cosine similarity** | How aligned two vectors are |
| **Vector store** | Index of vectors + metadata + nearest-neighbour search |
| **Load** | Read documents into the pipeline |
| **Chunk / overlap** | Split passages; repeat edges so rules are not cut |
| **k (top-k)** | How many chunks land on the desk |
| **Index time / query time** | Build the library / answer one question |
| **Metadata (source, page)** | What you cite in the UI |
| **Retrieval hit / recall@k** | Did a gold fact appear in the top k chunks? |
| **Faithfulness** | Did the written answer stay inside those chunks? |
| **Fine-tuning vs RAG** | Style/weights vs documents at question time |
| **Access filter** | Retrieve only chunks that user is allowed to see |
| **Chroma / FAISS / pgvector** | Example stores; the **job** is nearest neighbour |
| **FastAPI `POST /ask`** | Query-time route: retrieve → prompt → generate → JSON |
| **In-memory store** | Python list of `{text, vector, source}` used in the handbook bot |
| **google-genai / Gemini** | Chat (`gemini-2.0-flash`) and embeddings (`text-embedding-004`) |
| **CORSMiddleware** | Lets the Vite React app call FastAPI on another origin |
| **Gold questions** | Handbook facts you mark hit or miss |
