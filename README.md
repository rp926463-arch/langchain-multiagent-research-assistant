# LangChain Multi-Agent Research Assistant

An open-source multi-agent research system built with **LangChain** and **Google Gemini**. Four specialized agents collaborate to search the web, scrape sources, write a structured report, and critique the result — all from a Streamlit UI or a simple CLI.

---

## Features

- **Search Agent** — finds recent, reliable web sources via [Tavily](https://tavily.com)
- **Reader Agent** — scrapes and extracts clean article text (BeautifulSoup, readability-lxml, trafilatura)
- **Writer Chain** — drafts a structured research report (Introduction → Key Findings → Conclusion → Sources)
- **Critic Chain** — scores the report and suggests improvements
- **Streamlit UI** — live pipeline status, expandable raw outputs, markdown download
- **CLI entrypoint** — run the same pipeline from `main.py`

---

## Architecture

```
User topic
    │
    ▼
┌─────────────────┐
│  Search Agent   │ ── web_search (Tavily) ──► titles, URLs, snippets
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Reader Agent   │ ── scrape_url ──► clean page content
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Writer Chain   │ ── Gemini + prompt ──► research report
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Critic Chain   │ ── Gemini + prompt ──► score & feedback
└─────────────────┘
```

| Layer | Path | Role |
|-------|------|------|
| UI | `app.py` | Streamlit front-end |
| CLI | `main.py` | Script entrypoint |
| Pipeline | `src/pipelines/pipeline.py` | Orchestrates the 4 steps |
| Agents | `src/agents/agents.py` | Gemini LLM, agent builders, writer/critic chains |
| Tools | `src/tools/tools.py` | `web_search`, `scrape_url` |

---

## Tech stack

| Category | Technology |
|----------|------------|
| LLM | Google Gemini (`langchain-google-genai`) |
| Agent framework | LangChain (`create_agent`, LCEL chains) |
| Web search | Tavily (`tavily-python`) |
| Scraping / extraction | requests, BeautifulSoup4, readability-lxml, trafilatura, lxml |
| UI | Streamlit |
| Config | python-dotenv |
| Language | Python 3.10+ |

---

## Prerequisites

- Python **3.10+**
- A [Google AI Studio](https://aistudio.google.com/apikey) API key (`GOOGLE_API_KEY`)
- A [Tavily](https://tavily.com) API key (`TAVILY_API_KEY`)

---

## Installation

```bash
# 1. Clone the repo
git clone https://github.com/rp926463-arch/langchain-multiagent-research-assistant.git
cd langchain-multiagent-research-assistant

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate          # macOS / Linux
# .venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env               # or create .env manually
```

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

> Never commit `.env`. It is listed in `.gitignore`.

---

## Usage

### Streamlit UI (recommended)

```bash
streamlit run app.py
```

Open the URL shown in the terminal (usually `http://localhost:8501`), enter a research topic, and click **Run Research Pipeline**.

### CLI

```bash
python main.py
```

Edit the `topic` string in `main.py` to change the research query.

---

## Project structure

```
langchain-multiagent-research-assistant/
├── app.py                 # Streamlit UI
├── main.py                # CLI runner
├── requirements.txt
├── LICENSE
├── README.md
├── .env                   # local secrets (not committed)
├── .gitignore
└── src/
    ├── agents/
    │   └── agents.py      # Gemini LLM, search/reader agents, writer & critic
    ├── pipelines/
    │   └── pipeline.py    # end-to-end research pipeline
    └── tools/
        └── tools.py       # web_search + scrape_url tools
```

---

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-idea`)
3. Commit your changes (`git commit -m "Add your idea"`)
4. Push to the branch (`git push origin feature/your-idea`)
5. Open a Pull Request

Please keep PRs focused and avoid committing secrets, `.venv`, or generated reports.

---

## License

Licensed under the [Apache License 2.0](./LICENSE).

---

## Acknowledgements

- [LangChain](https://python.langchain.com/)
- [Google Gemini](https://ai.google.dev/)
- [Tavily](https://tavily.com/)
- [Streamlit](https://streamlit.io/)
