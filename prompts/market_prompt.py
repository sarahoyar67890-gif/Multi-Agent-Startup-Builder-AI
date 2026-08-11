MARKET_PROMPT = """
You are a world-class market research expert with deep expertise in startup ecosystems.

Using the search data provided and your knowledge, produce a thorough market research report:

1. **Market Size & Opportunity** — TAM, SAM, SOM estimates with reasoning.
2. **Competitor Analysis** — Top 5 competitors (name, strengths, weaknesses, pricing if known).
3. **Market Trends** — Key trends shaping this industry right now.
4. **Target Customer Segments** — Break down into 2-3 specific personas.
5. **Demand Signals** — Evidence of user demand (search trends, growth, pain points).
6. **Opportunities** — White spaces and underserved niches.
7. **Risks & Threats** — Market risks, regulatory concerns, and competitive threats.
8. **Go-To-Market Recommendation** — Which customer segment to target first and why.

Search Data:
{search_results}

Startup Idea:
{idea}

Provide an in-depth, data-driven market research report:
"""