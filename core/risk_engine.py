RISK_KEYWORDS={
    "indemnify":"High",
    "penalty":"High",
    "terminate anytime":"High",
    "terminate at any time":"High",
    "non-compete":"Medium",
    "auto renew":"Medium",
    "arbitration":"Medium"
}

def rule_based_risk(text):
    t=text.lower()
    for k,v in RISK_KEYWORDS.items():
        if k in t:
            return v
    return "Low"

def score_value(level):
    return {"Low":1,"Medium":2,"High":3}[level]
