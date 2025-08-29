# 🚀 Leads Generation with Multi-Agent System

This project is a multi-agent lead generation system built using [CrewAI](https://github.com/joaomdmoura/crewai), [LangChain](https://www.langchain.com/), and custom tools like Google Maps scraping. It scrapes business data, scores and enriches it with competitive intelligence, and exports the results as a CSV — all guided by LLM agents like Gemini.

---

## 📁 Project Structure

```
leads_agents/
├── src/
│   └── leads_generation/
│       ├── main.py               # Entry point to run the crew
│       ├── crew.py               # Crew setup and logic
│       ├── agents/               # LeadScraper, LeadScorer, PitchCrafter agents
│       ├── tasks/                # Tasks assigned to each agent
│       ├── tools/                # Custom tools (Google Maps, etc.)
│       └── utils.py              # Utility functions (JSON extract, formatting, etc.)
├── Makefile                      # CLI shortcuts (run, train, test, reset)
├── pyproject.toml                # Project metadata and dependencies
├── knowledge/                    # Preloaded user preferences
├── crew_output.log.txt           # Last run’s crew output
└── tests/                        # Optional: Unit and integration tests
```

---

## 🛠 Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/leads_generation.git
cd leads_generation
```

### 2. Create virtual environment

```bash
make venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
make install
```

---

## 🔐 Set Up API Keys

Create a `.env` file in the root directory with the following:

```
GOOGLE_MAPS_API_KEY=your_google_maps_api_key
GEMINI_API_KEY=your_gemini_api_key
```

---

## 🚀 Run the Lead Generation

```bash
make run
```

If you face module errors, run with `PYTHONPATH`:

```bash
PYTHONPATH=src uv run run_crew
```

---

## 📦 Other Makefile Commands

| Command       | Description                                               |
| ------------- | --------------------------------------------------------- |
| `make run`    | Run the lead generation crew                              |
| `make train`  | Train agents: `make train iterations=5 filename=out.json` |
| `make test`   | Test flow: `make test iterations=3 model=gpt-4o`          |
| `make replay` | Replay task: `make replay task_id=abc123`                 |
| `make clean`  | Remove `.pyc`, caches, and temp files                     |
| `make reset`  | Full reset and reinstall                                  |

---

## ✅ Output

* CSV file: `leads_<industry>_<location>_<timestamp>.csv`
* Each lead contains:

  * Business details
  * Score
  * Competitor info
  * Outreach pitch

---

## 🧪 Example CSV

| Business Name | Website | Competitor Info     | Pitch |
| ------------- | ------- | ------------------- | ----- |
| ABC Dental    | abc.com | - XYZ Dental nearby | ...   |

---

## 🧩 Tech Stack

* Python 3.10–3.13
* CrewAI + LangChain
* Google Maps API
* Gemini (LLM)
* Hatchling for packaging
* `uv` and `make` for setup automation

---

## 🧯 Troubleshooting

### ❌ `ModuleNotFoundError: No module named 'leads_generation'`

**Fix**: Run using the correct `PYTHONPATH`:

```bash
PYTHONPATH=src uv run run_crew
```

Make sure your `pyproject.toml` contains:

```toml
[tool.hatch.build]
sources = ["src"]

[tool.hatch.build.targets.wheel]
packages = ["leads_generation"]
```

---

### ❌ `ModuleNotFoundError: No module named 'langchain_google_genai'`

**Fix**: Install it manually:

```bash
pip install langchain-google-genai
```

If it's not in PyPI, install from GitHub:

```bash
pip install git+https://github.com/langchain-ai/langchain.git@master
```

---

### ❌ `make: *** missing separator`

**Fix**: Make sure your Makefile uses **tabs**, not spaces. Every command under a target (`run:`, `install:`) must begin with a tab.

---

### ❌ Environment not found

If `make run` gives `ModuleNotFoundError`, ensure `.venv` exists and is activated:

```bash
make venv
source .venv/bin/activate
make install
```

---

## 👩‍💻 Author

**Ayushi Saxena**
📧 [ayushisaxena22050@gmail.com](mailto:ayushisaxena22050@gmail.com)

---