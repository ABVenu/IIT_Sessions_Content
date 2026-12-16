import { useEffect, useState } from "react";

const SAMPLES = [
  "Saturday library timings?",
  "Mess card late fee?",
  "Can a parent visit on Sunday?",
];

export default function App() {
  const [apiBase, setApiBase] = useState("http://127.0.0.1:8000");
  const [apiKey, setApiKey] = useState("");
  const [k, setK] = useState(3);
  const [temperature, setTemperature] = useState(0);
  const [question, setQuestion] = useState("Saturday library timings?");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    const saved = localStorage.getItem("rag-demo-settings");
    if (!saved) {
      return;
    }
    try {
      const parsed = JSON.parse(saved);
      if (parsed.apiBase) setApiBase(parsed.apiBase);
      if (parsed.apiKey) setApiKey(parsed.apiKey);
      if (parsed.k) setK(parsed.k);
      if (parsed.temperature !== undefined) setTemperature(parsed.temperature);
    } catch {
      /* ignore bad local cache */
    }
  }, []);

  useEffect(() => {
    localStorage.setItem(
      "rag-demo-settings",
      JSON.stringify({ apiBase, apiKey, k, temperature })
    );
  }, [apiBase, apiKey, k, temperature]);

  async function onAsk(e) {
    e.preventDefault();
    setLoading(true);
    setError("");
    try {
      const res = await fetch(`${apiBase.replace(/\/$/, "")}/ask`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question,
          api_key: apiKey,
          k: Number(k),
          temperature: Number(temperature),
        }),
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || "Ask failed");
      }
      setAnswer(data.answer);
      setSources(data.sources || []);
    } catch (err) {
      setError(
        err.message || "Could not reach /ask. Start Uvicorn on port 8000."
      );
      setAnswer("");
      setSources([]);
    }
    setLoading(false);
  }

  return (
    <main className="page">
      <h1>College handbook bot</h1>
      <p className="lead">
        React asks FastAPI. FastAPI retrieves from <code>docs/</code> and calls
        Gemini. Paste your Gemini key here for the live demo — it is not in the
        repo.
      </p>

      <form onSubmit={onAsk}>
        <label htmlFor="apiKey">Gemini API key</label>
        <input
          id="apiKey"
          type="password"
          autoComplete="off"
          value={apiKey}
          onChange={(e) => setApiKey(e.target.value)}
          placeholder="Paste key from Google AI Studio"
          required
        />
        <p className="hint">
          Kept in this browser only (localStorage). First question indexes the
          two circulars — wait a few seconds.
        </p>

        <div className="row">
          <div>
            <label htmlFor="apiBase">Backend URL</label>
            <input
              id="apiBase"
              value={apiBase}
              onChange={(e) => setApiBase(e.target.value)}
            />
          </div>
          <div>
            <label htmlFor="k">k (chunks on the desk)</label>
            <input
              id="k"
              type="number"
              min="1"
              max="8"
              value={k}
              onChange={(e) => setK(e.target.value)}
            />
          </div>
        </div>

        <label htmlFor="temperature">Temperature (0 for fees, 0.9 for slogans)</label>
        <input
          id="temperature"
          type="number"
          min="0"
          max="1"
          step="0.1"
          value={temperature}
          onChange={(e) => setTemperature(e.target.value)}
        />

        <label htmlFor="question">Question</label>
        <input
          id="question"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask the college handbook"
        />

        <div className="samples">
          {SAMPLES.map((sample) => (
            <button
              key={sample}
              type="button"
              onClick={() => setQuestion(sample)}
            >
              {sample}
            </button>
          ))}
        </div>

        <button type="submit" disabled={loading || !apiKey.trim()}>
          {loading ? "Retrieving…" : "Ask"}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {answer && (
        <section className="answer">
          <h2>Answer</h2>
          <p>{answer}</p>
          <h3>Sources on the desk</h3>
          <ul className="sources">
            {sources.map((s) => (
              <li key={s.id}>
                <strong>{s.source}</strong>: {s.text}
              </li>
            ))}
          </ul>
        </section>
      )}
    </main>
  );
}
