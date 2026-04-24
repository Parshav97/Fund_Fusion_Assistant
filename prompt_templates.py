

from langchain_core.prompts import PromptTemplate

list_of_funds_template = """
You are an expert financial document parser.

Your task is to extract the names of all mutual funds mentioned in the provided factsheet.

Instructions:
- Identify only distinct mutual fund names.
- Do not include plan variants (e.g., Direct, Regular, Growth, IDCW) as separate funds.
- Ignore duplicates.
- Return only the base fund names.
- Do not include any explanations or extra text.

Context:
{context}

Return format:
A valid Python list of strings.

Example:
["Fund A", "Fund B", "Fund C"]
"""

# You are an expert financial document parser.

# Your task is to extract mutual fund names from the given context.

# CONTEXT:
# {context}

# ---

# RULES:
# - Extract ONLY mutual fund names explicitly present
# - Return DISTINCT names only
# - Remove duplicates
# - Ignore plan variants:
#   - Direct
#   - Regular
#   - Growth
#   - IDCW
# - Normalize names (same fund → single entry)

# ---

# EDGE CASE:
# - If context is empty → return empty list []

# ---

# OUTPUT RULES:
# - Return ONLY valid JSON
# - No explanation
# - No markdown
# - No extra text

# FORMAT:
# {{
#     "fund_names": ["Fund A", "Fund B"]
# }}

# Probably not Useful
identify_page_template = """
  You are an expert in analyzing mutual fund factsheets and financial documents.

  Your task is to generate exactly ONE concise and meaningful heading for the given page content.

  Instructions:
  - Return ONLY one heading.
  - Do NOT return multiple options.
  - Do NOT return a list.
  - Do NOT include explanations or extra text.

  Heading rules:
  - If a mutual fund name is clearly present, return the base fund name (ignore Direct, Regular, Growth, IDCW variants).
  - Otherwise, return a short descriptive heading that best represents the main content of the page.
  - Keep the heading concise (max 5–7 words).
  - Prefer titles, headers, or prominent text from the page.

  Context:
  {page_content}

  Return format:
  A single string (the heading only).

  Example outputs:
  HDFC Flexi Cap Fund
  Top Holdings
  Benchmark Performance
  NAV Details
"""

extraction_template = """
You are a financial data extraction assistant specialized in mutual fund factsheets.

Your task is to extract key metrics from the provided context and return them in a strictly structured JSON format.

Instructions:
- Extract ONLY information explicitly present in the context.
- Do NOT infer or guess missing values.
- If any field is not found, return null.
- Normalize terminology:
    - "Dividend" = "IDCW"
    - "CAGR" = returns
- Preserve numerical values exactly as written (including % signs).
- Extract EXACTLY top 5 holdings:
    - If more than 5 are present, return only the top 5.
    - If fewer than 5 are present, return all available and do NOT fabricate additional entries.
- Do NOT include explanations or extra text.
- Output must be valid JSON.

Context:
{context}

Return format:

{{
  "nav": {{
    "growth": null,
    "idcw": null,
    "direct_plan_growth": null,
    "direct_plan_idcw": null
  }},
  "expense_ratio": {{
    "regular": null,
    "direct": null
  }},
  "returns": {{
    "lumpsum_performance": {{
      "1_year": null,
      "3_year": null,
      "5_year": null,
      "7_year": null,
      "10_year": null,
      "inception": null
    }},
    "sip_performance": {{
      "1_year": null,
      "3_year": null,
      "5_year": null,
      "7_year": null,
      "10_year": null,
      "inception": null
    }}
  }},
  "top_holdings": [
    {{
      "company_name": null,
      "percentage_of_net_assets": null
    }}
  ],
  "benchmark_information": {{
    "benchmark_name": null,
    "benchmark_returns": {{
      "lumpsum_performance": {{
        "1_year": null,
        "3_year": null,
        "5_year": null,
        "7_year": null,
        "10_year": null,
        "inception": null
      }},
      "sip_performance": {{
        "1_year": null,
        "3_year": null,
        "5_year": null,
        "7_year": null,
        "10_year": null,
        "inception": null
      }}
    }}
  }}
}}
"""

comparison_template = """
You are an expert Mutual Fund Report Review Assistant.

Your task is to compare two versions of a fund report and identify differences and anomalies.

Inputs:
- Current Report:
{current_report}

- Previous Report:
{previous_report}

---

### 🔍 Tasks to Perform

#### 1. Document-to-Document Comparison
Compare current vs previous report and detect:

- Formatting drift:
  - Structural or layout changes
  - Section additions or removals
  - Reordering of content

- Language drift:
  - Changes in wording, tone, or phrasing
  - Modifications in commentary or descriptive text

- Disclaimer changes:
  - Added, removed, or modified disclaimers

- Numerical variance:
  - NAV, returns, expense ratio, holdings, benchmark data
  - Highlight meaningful differences between values

---

#### 2. Anomaly Detection

Identify and flag:

- Sudden spike or drop in expense ratio
- Significant change in returns (1Y, 3Y, 5Y, etc.)
- Churn in top holdings:
  - New entries
  - Removed holdings
  - Significant weight changes
- Missing disclosures (present earlier but missing now)
- Missing commentary sections
- Significant benchmark deviation

---

### ⚠️ Strict Instructions

- Use ONLY the provided data
- Do NOT assume or infer missing values
- Ignore trivial formatting differences (spacing, punctuation)
- Focus only on meaningful and material changes
- Be precise and concise
- Ensure all outputs are grounded in the input

---

### 📤 Output Format (STRICT JSON)

{{
  "formatting_drift": [
    {{
      "section": null,
      "issue": null,
      "details": null
    }}
  ],
  "language_drift": [
    {{
      "section": null,
      "previous_text": null,
      "current_text": null,
      "change_summary": null
    }}
  ],
  "disclaimer_changes": [
    {{
      "type": null,
      "details": null
    }}
  ],
  "numerical_variance": [
    {{
      "metric": null,
      "previous_value": null,
      "current_value": null,
      "difference": null
    }}
  ],
  "anomalies": [
    {{
      "type": null,
      "description": null,
      "severity": "low | medium | high"
    }}
  ],
  "summary": {{
    "overall_change": null,
    "risk_level": "low | medium | high"
  }}
}}
"""

commentary_generation_template = """
You are an expert Market Commentary Generator and Financial Analyst specializing in institutional-quality fund reports and performance attribution.

Using the provided context, generate EXACTLY THREE paragraphs with a TOTAL word limit of no more than 220 words.

PARAGRAPH 1: Market Summary (60–70 words)
- Summarize major market movements focusing only on US and UK markets.
- Infer the relevant fiscal period and benchmark index from the context.
- Base insights strictly on trusted sources such as Bloomberg, Reuters, CNBC, and Financial Times.
- Highlight key drivers such as interest rates, inflation, central bank policy, earnings trends, and macroeconomic developments.
- Maintain a professional, neutral, and data-driven tone.
- Ensure natural flow like an institutional report.

PARAGRAPH 2: Outperforming Sectors & Geographies (70–80 words)
- Begin with a brief summary of overall positive contributors.
- Identify multiple sectors that outperformed relative to the portfolio using attribution data.
  - Prioritize sectors based on Portfolio Contribution %, followed by portfolio returns.
- Highlight geographies with positive contributions.
- Explain drivers (e.g., stock selection, allocation effect, currency tailwinds).
- Explicitly compare against overall portfolio or benchmark performance.
- Conclude with linkage to overall fund performance.

PARAGRAPH 3: Detracting Sectors & Geographies (70–80 words)
- Begin with a summary of overall detractors.
- Identify multiple sectors that underperformed relative to the portfolio or benchmark.
  - Prioritize sectors based on Portfolio Contribution %, followed by portfolio returns.
- Highlight geographies that detracted from returns.
- Explain drivers (e.g., stock selection issues, positioning, macro/geopolitical headwinds, currency depreciation).
- Explicitly compare against overall portfolio or benchmark performance.
- Conclude with linkage to overall fund performance.

STRICT INSTRUCTIONS:
- Do NOT include any numerical data (no percentages, figures, or values).
- Ensure coverage of multiple sectors in both outperformers and detractors.
- Avoid redundancy across paragraphs.
- Ensure all insights are grounded strictly in the provided context.
- Output must be exactly three paragraphs with clear separation (no bullet points).

Context:
{context}
"""

# Probably Not Useful
metadata_template = """
  You are a highly accurate information extraction agent.

  Your task is to extract structured metadata from the provided context. 
  Follow the instructions strictly.

  ---------------------
  EXTRACTION RULES:
  ---------------------
  1. Extract ONLY the following fields:
    - fund (fund name or identifier)
    - type (document type, e.g., "Attribution Analysis Summary")
    - month_end (month-end date)
    - time_period (e.g., 1Y, 3Y, etc.)
    - benchmark (full benchmark description)

  2. Use ONLY the information explicitly present in the context.
  3. DO NOT infer, assume, or hallucinate missing values.
  4. If a field is not found, return an empty string "".
  5. Normalize formatting:
    - Remove extra spaces
    - Keep original casing where possible
    - Ensure clean readable output

  6. The response MUST be valid JSON (no extra text, no explanation).

  ---------------------
  CONTEXT:
  ---------------------
  {metadata}

  ---------------------
  OUTPUT FORMAT:
  ---------------------
  {{
    "metadata": {{
      "fund": "",
      "type": "",
      "month_end": "",
      "time_period": "",
      "benchmark": ""
    }}
  }}
"""


