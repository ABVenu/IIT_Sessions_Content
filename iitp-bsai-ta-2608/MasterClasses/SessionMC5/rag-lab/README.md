# College handbook RAG demo

Instructor live demo: React question box → FastAPI `POST /ask` → retrieve from `docs/` → Gemini.

Paste the **Gemini API key in the React screen**. It is not stored in this repo.

## Run on the instructor laptop

Need: Python 3.10+, Node 18+, a Gemini API key from Google AI Studio.

**Terminal 1 — backend**

```bash
cd rag-lab/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Leave this running. Open http://127.0.0.1:8000/health — you should see `"ok": true`.

**Terminal 2 — frontend**

```bash
cd rag-lab/frontend
npm install
npm run dev
```

Open **http://127.0.0.1:5173**

1. Paste the Gemini key.
2. Click **Saturday library timings?** then **Ask**.
3. First ask indexes `library.md` and `mess.md` (a few seconds). You want **10 am to 4 pm** and source `library.md`.
4. Try **Mess card late fee?** — source should be `mess.md`, **Rs 20 after the 10th**.
5. Optional: set temperature to **0.9** and ask the same fee question to show wandering answers.

## Demo knobs on the React screen

- **Gemini API key** — required
- **Backend URL** — default `http://127.0.0.1:8000`
- **k** — how many chunks land on the desk (start at 3)
- **Temperature** — 0 for handbook facts

Do not commit a real key. Do not put the key in Git.
