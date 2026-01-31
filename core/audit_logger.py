import json
from datetime import datetime

def log_event(data):
    entry={"timestamp":str(datetime.now()),**data}

    try:
        with open("data/audit_logs.json","r") as f:
            logs=json.load(f)
    except:
        logs=[]

    logs.append(entry)

    with open("data/audit_logs.json","w") as f:
        json.dump(logs,f,indent=2)
