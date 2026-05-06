from dotenv import load_dotenv
import os
load_dotenv()

OPENAI_APIKEY = os.getenv("OPENAI_APIKEY")
PINECONE_APIKEY = os.getenv("PINECONE_APIKEY")
EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIMENSIONS = 1024
SERVERLESS_SPEC_CLOUD = "aws"
SERVERLESS_SPEC_REGION = "us-east-1"
PROJECT_PATH = "C:\\Users\\parnahta\\Documents\\Capstone Project"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
OPENAI_MODEL = "gpt-5.2"

SECTION_KEYWORDS = {
    "nav": ["nav", "net asset value", "aum price", "unit price", "nav history", 
 "growth nav", "idcw nav", "dividend nav", "direct nav", "regular nav"],

    "returns": ["returns", "performance", "cagr", "absolute return", 
 "1 year return", "3 year return", "5 year return", 
 "7 year return", "10 year return", "since inception"],

    "sip": ["sip", "systematic investment plan", "sip returns", 
 "sip performance", "sip cagr"],

    "holdings": ["holdings", "top holdings", "portfolio", "portfolio allocation",
 "equity holdings", "stock allocation", "sector allocation",
 "asset allocation", "portfolio composition"],

    "benchmark": ["benchmark", "benchmark index", "index", 
 "benchmark performance", "index returns", "comparison"],

    "expense_ratio": ["expense ratio", "ter", "total expense ratio", 
 "fund expenses", "direct expense", "regular expense"],

    "disclaimer": ["disclaimer", "risk factors", "statutory disclosure", 
 "legal text", "mandatory disclosure", "notes"],

    "fund_info": ["fund name", "scheme name", "fund category", 
 "inception date", "fund manager", "amc", "scheme details"],

    "commentary": ["commentary", "fund manager commentary", "market outlook",
 "investment strategy", "strategy", "analysis"],

    "anomaly": ["change", "variance", "difference", "delta", 
 "increase", "decrease", "spike", "drop", 
 "churn", "deviation", "drift"],

    "comparison": ["comparison", "previous vs current", "historical comparison",
 "version change", "diff", "audit", "validation"],

    "source_of_truth": ["source of truth", "excel data", "attribution file", 
 "validated data", "official data", "reference data"],
}

ATTRIBUTION_TABLES_HEADER_SIZE = 3

TABLES_IN_SINGLE_LINE = 2

TABLES_SHOULD_CONTAIN = ["attribution", "contributors", "detractors"]

TABLES = {
    "Asset Class Alt Attribution" : {
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Asset Class Alloc.","Security Selection","Active Contrib."],
    },
    "Asset Class Attribution": {
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Asset Class Alloc.","Security Selection","Active Contrib."],
    },
    "U.S. Equity Market Cap Quintile Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Quintile Alloc.","Security Selection","Active Contrib."],
    },
    "Non-U.S. Equity Market Cap Quintile Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Quintile Alloc.","Security Selection","Active Contrib."],
    },
    "Total Equity Market Cap Quintile Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Quintile Alloc.","Security Selection","Active Contrib."],
    },
    "Total Dividend Yield Quintile Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Quintile Alloc.","Security Selection","Active Contrib."],
    },
    "U.S. Dividend Yield Quintile Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Quintile Alloc.","Security Selection","Active Contrib."],
    },
    "Non U.S. Dividend Yield Quintile Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Quintile Alloc.","Security Selection","Active Contrib."],
    },
    "U.S. Equity Sector Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Sector Alloc.","Security Selection","Active Contrib."],
    },
    "Non-U.S. Equity Sector Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Sector Alloc.","Security Selection","Active Contrib."],
    },
    "Total Equity Sector Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Sector Alloc.","Security Selection","Active Contrib."],
    },
    "Fixed Income Sector Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Sector Alloc.","Security Selection","Active Contrib."],
    },
    "Top Relative Equity Contributors":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Active Contrib."],
    },
    "Top Relative Equity Detractors":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Active Contrib."],
    },
    "Non-US Equity Region Attribution":{
        "table_columns" : ["Avg. Port. Weight","Avg. IX Weight %","Weight Difference","Port. Return %","IX Return %","Return Difference","Port. Contrib to Ret.","IX Contrib to Ret","Currency Impact","Region Alloc.","Security Selection","Active Contrib."],
    },
}

CACHE_TOP_K = 3

CACHE_DISTANCE_THRESHOLD = 0.45

# Optional TTL for cache entries (seconds). 0 = disabled.
CACHE_TTL_SEC = 0

CACHE_STATUS = 1 # ACTIVE
# CACHE_STATUS = 0 # INACTIVE

MEMORYSAVER = True

MONGO_USER=os.getenv("MONGO_USER")
MONGO_PWD=os.getenv("MONGO_PWD")