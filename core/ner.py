import re

def extract_entities(text):
    entities=[]

    for d in re.findall(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',text):
        entities.append({"text":d,"label":"DATE"})

    for m in re.findall(r'₹\s?\d+(?:,\d+)*|\$\s?\d+(?:,\d+)*',text):
        entities.append({"text":m,"label":"MONEY"})

    for o in re.findall(r'\b[A-Z][A-Za-z]+\s(?:Ltd|LLP|Company|Corporation)\b',text):
        entities.append({"text":o,"label":"ORG"})

    for g in re.findall(r'\b(India|Delhi|Mumbai|Chennai|Bangalore|Hyderabad)\b',text):
        entities.append({"text":g,"label":"GPE"})

    return entities
