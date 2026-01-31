import streamlit as st
from core.file_parser import extract_text
from core.language import detect_language
from core.clause_extractor import extract_clauses
from core.ner import extract_entities
from core.risk_engine import rule_based_risk, score_value
from core.summarizer import generate_summary
from core.audit_logger import log_event

st.set_page_config(page_title="GenAI Legal Assistant", layout="wide")

st.sidebar.title("⚖️ GenAI Legal Assistant")
uploaded_file = st.sidebar.file_uploader("Upload Contract", type=["pdf","docx","txt"])

st.title("GenAI Legal Assistant for SMEs")

def risk_badge(r):
    return {"High":"🔴 High","Medium":"🟠 Medium","Low":"🟢 Low"}[r]

if uploaded_file:
    file_type = uploaded_file.name.split(".")[-1]
    text = extract_text(uploaded_file, file_type)

    lang = detect_language(text)
    clauses = extract_clauses(text)
    entities = extract_entities(text)

    total = 0
    results = []

    for c in clauses[:15]:
        risk = rule_based_risk(c["text"])
        total += score_value(risk)
        results.append({"id":c["id"],"risk":risk,"text":c["text"]})

    score = round((total/(len(results)*3))*10,2) if results else 0

    st.metric("Contract Risk Score", f"{score}/10")

    tab1,tab2,tab3 = st.tabs(["Summary","Clauses","Entities"])

    with tab1:
        st.subheader("Contract Summary")
        st.write(generate_summary(text))
        st.write("Language:",lang)

    with tab2:
        for r in results:
            with st.expander(f"Clause {r['id']} – {risk_badge(r['risk'])}"):
                st.write(r["text"])

    with tab3:
        if entities:
            st.table(entities)
        else:
            st.info("No entities found")

    log_event({"file":uploaded_file.name,"risk_score":score,"language":lang})

else:
    st.info("Upload a contract from sidebar")

st.caption("Hackathon Project – Privacy First")
