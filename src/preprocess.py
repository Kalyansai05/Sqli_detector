
import re
import pandas as pd

SQL_KEYWORDS = [
    "select","union","insert","update","delete","drop","where","or","and",
    "sleep","exec","xp_","benchmark","load_file","outfile","information_schema"
]

def normalize_text(s: str) -> str:
    if not isinstance(s, str):
        s = str(s)
    s = s.strip().lower()
    return s

def count_special_chars(s: str) -> int:
    return sum(1 for ch in s if not ch.isalnum() and not ch.isspace())

def digits_count(s: str) -> int:
    return sum(1 for ch in s if ch.isdigit())

def has_sql_keyword(s: str) -> int:
    # simple token check
    s2 = re.sub(r'[^a-z0-9 ]',' ', s.lower())
    tokens = s2.split()
    return int(any(k in tokens for k in SQL_KEYWORDS))

def contains_sql_comment(s: str) -> int:
    return int("--" in s or "#" in s or "/*" in s)

def features_from_text(series):
    """
    series: iterable of strings
    returns: pandas.DataFrame of numeric features
    """
    s = pd.Series(series).astype(str)
    df = pd.DataFrame()
    df['len'] = s.apply(len)
    df['digits'] = s.apply(digits_count)
    df['special_chars'] = s.apply(count_special_chars)
    df['has_sql_kw'] = s.apply(has_sql_keyword)
    df['has_sql_comment'] = s.apply(contains_sql_comment)
    return df
