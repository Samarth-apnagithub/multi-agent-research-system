# 🤖 Multi-Agent Research & Report Generation System

An AI-powered research assistant that uses multiple specialized agents to search, analyze, write, and improve research reports from a user-provided topic.

Instead of relying on a single LLM response, the system follows a structured multi-agent workflow to produce organized research output.

## ✨ Features

- **🔎 Search Agent** – Finds relevant information related to the research topic.
- **📖 Reader Agent** – Processes and extracts useful information from research sources.
- **✍️ Writer Agent** – Generates a structured research report using the collected content.
- **🧠 Critic Agent** – Reviews the generated report and provides feedback.
- **🖥️ Streamlit Interface** – Provides a simple interface to enter topics and view research results.

## ⚙️ How It Works

The system follows a four-stage research pipeline:

1. **Topic Input:** The user enters a research topic.
2. **Search:** The Search Agent gathers relevant information.
3. **Reading & Analysis:** The Reader Agent processes the collected content.
4. **Report Generation:** The Writer Agent creates a structured report.
5. **Review:** The Critic Agent evaluates the report and generates feedback.

## 🏗️ Project Structure

```text
multi-agent-research-system/
│
├── agents.py          # Defines the AI agents and LLM chains
├── app.py             # Streamlit application interface
├── pipeline.py        # Coordinates the multi-agent workflow
├── tools.py           # Research and information retrieval tools
├── requirements.txt   # Python dependencies
├── .gitignore         # Files excluded from Git
└── README.md          # Project documentation
```

## 🛠️ Tech Stack

- **Python** – Core programming language
- **Streamlit** – User interface
- **LangChain** – LLM orchestration and agent workflows
- **OpenAI API** – Language model integration
- **Web Search & Scraping Tools** – Research information retrieval

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Samarth-apnagithub/multi-agent-research-system.git
```

### 2. Navigate to the project directory

```bash
cd multi-agent-research-system
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your API key

Set your OpenAI API key in PowerShell:

```powershell
$env:OPENAI_API_KEY="your_openai_api_key"
```

Keep your API key private. Never upload it to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | API key used for OpenAI model access |

## 🎯 Project Objective

This project explores how multiple specialized AI agents can collaborate to automate research and report generation.

It demonstrates practical concepts such as LLM orchestration, tool integration, information retrieval, sequential workflows, and AI-generated content evaluation.

## 👨‍💻 Author

**Samarth Chawla**

- GitHub: [@Samarth-apnagithub](https://github.com/Samarth-apnagithub)

---

⭐ If you find this project interesting, consider giving the repository a star!

