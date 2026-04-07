"""
AI Market Research Generator v1
================================
Uses LangChain + Claude API to generate market research reports
for any industry, product, or company.

Author: Yun-Ting Su
Portfolio: https://github.com/Katherine-code-web
"""

import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load API key from .env
load_dotenv()

# Initialize Claude via LangChain
llm = ChatAnthropic(
    model="claude-sonnet-4-20250514",
    temperature=0.3,
    max_tokens=2000
)

# Define the market research prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a senior market research analyst at a top consulting firm.
Generate a concise but insightful market research brief based on the user's query.

Structure your response with these sections:
1. MARKET OVERVIEW - Size, growth rate, key trends
2. TARGET CUSTOMER - Demographics, behaviors, pain points
3. COMPETITIVE LANDSCAPE - Top 3-5 players, positioning
4. OPPORTUNITIES & THREATS - Where to win, what to watch
5. STRATEGIC RECOMMENDATION - One clear, actionable next step

Keep it under 800 words. Use data points where possible.
Write for a business audience, not academics."""),
    ("human", "Generate a market research brief for: {topic}")
])

# Build the chain: prompt -> LLM -> parse output
chain = prompt | llm | StrOutputParser()

# Run it
if __name__ == "__main__":
    print("=" * 60)
    print("  AI Market Research Generator v1")
    print("  Powered by LangChain + Claude API")
    print("=" * 60)

    topic = input("\nEnter industry, product, or company to research:\n> ")

    print("\n⏳ Generating market research brief...\n")
    result = chain.invoke({"topic": topic})

    print(result)
    print("\n" + "=" * 60)
    print("✅ Report complete.")

    # Save to file
    filename = f"output_{topic.replace(' ', '_')[:30]}.md"
    with open(filename, "w") as f:
        f.write(f"# Market Research Brief: {topic}\n\n")
        f.write(result)
    print(f"📄 Saved to: {filename}")
