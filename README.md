# AI Market Research Generator

A multi-agent AI system that generates comprehensive market research reports. Three specialized AI agents — Market Analyst, Consumer Strategist, and Competitive Intelligence — research a topic independently, then a Synthesizer merges their findings into an executive brief.

Built with LangChain + Claude API + Streamlit.

**[Live Demo](https://ai-market-research-agent-7kemqnzvv8gyax33wtjmws.streamlit.app/)**

---

## The Problem

Market research is expensive and slow. A single report from a consulting firm costs $5,000–$50,000 and takes weeks. Startups and small teams often skip research entirely or rely on gut instinct. This tool generates a structured, multi-perspective market research brief in under 60 seconds.

---

## How It Works

```
User enters a topic (e.g., "RTD tea market in the US")
        |
        +-- Market Analyst --> size, growth, trends
        +-- Consumer Strategist --> segments, behaviors, pain points
        +-- Competitive Intel --> players, positioning, white space
        |
        v
   Synthesizer --> Executive Brief with strategic recommendations
```

Each agent has a specialized system prompt modeled after analysts at top consulting firms. The Synthesizer merges all three perspectives into a single executive brief written for a CEO audience.

---

## Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/Katherine-code-web/ai-market-research-agent.git
cd ai-market-research-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up API key

Create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your-api-key-here
```

Get your key at [console.anthropic.com](https://console.anthropic.com).

### 4. Run

```bash
# Web interface
streamlit run app.py

# Command line (multi-agent)
python3 multi_agent_research.py

# Command line (single agent)
python3 market_research_agent.py
```

---

## Project Structure

```
ai-market-research-agent/
|-- app.py                      # Streamlit web interface
|-- multi_agent_research.py     # Multi-agent CLI version
|-- market_research_agent.py    # Single-agent CLI version (v1)
|-- requirements.txt            # Python dependencies
|-- .env                        # API key (not tracked in git)
|-- .gitignore
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| LLM | Claude API (Anthropic) |
| Orchestration | LangChain (ChatPromptTemplate, Chain, OutputParser) |
| Web UI | Streamlit |
| Language | Python 3.13 |

---

## Key Technical Decisions

**Why multi-agent instead of one long prompt?**
Splitting research across specialized agents produces higher-quality output than a single monolithic prompt. Each agent focuses on one domain, reducing hallucination and improving depth. This mirrors how real consulting teams operate.

**Why LangChain?**
LangChain's chain abstraction (prompt | llm | parser) makes it easy to compose, swap, and extend agents. Switching from Claude to GPT-4 requires changing one line, not rewriting the application.

**Why Streamlit?**
Fastest path from Python script to shareable web app. Non-technical stakeholders can use the tool without touching a terminal.

---

## Example Output

**Topic:** Ready-to-drink coffee market in the US

The system generates:
- **Executive Brief** -- 500-word synthesis with strategic recommendations
- **Market Analyst Report** -- TAM/SAM/SOM, 8.2% CAGR, 3-year projections
- **Consumer Report** -- Primary segments, purchase triggers, unmet needs
- **Competitive Map** -- Top 5 players, market share, white space opportunities

---

## Future Roadmap

- [ ] Add web search agent (real-time data via Tavily or SerpAPI)
- [ ] Export reports as PDF
- [ ] Add RAG pipeline for company-specific document analysis
- [ ] Deploy to Streamlit Cloud for public access

---

## Author

**Yun-Ting Su** | Boston University MSBA (Expected Dec 2026)

[LinkedIn](https://linkedin.com/in/yun-ting-su-867b70364) | [GitHub](https://github.com/Katherine-code-web) | [Email](mailto:kt0704@bu.edu)
