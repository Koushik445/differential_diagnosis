import streamlit as st

from backend.entity_extractor import extract_symptoms
from backend.diagnosis_engine import diagnose
from backend.knowledge_lookup import get_description, get_precautions


st.title("Clinical Differential Diagnosis System")


text = st.text_area(
    "Enter patient symptoms or clinical description"
)

if st.button("Analyze"):

    symptoms = extract_symptoms(text)

    st.subheader("Extracted Symptoms")
    st.write(symptoms)

    diseases = diagnose(symptoms)

    st.subheader("Possible Diseases")

    for disease, score in diseases:

        st.markdown(f"### {disease} (score: {score})")

        desc = get_description(disease)

        st.write(desc)

        precautions = get_precautions(disease)

        if precautions:

            st.write("Precautions:")

            for p in precautions:
                st.write("•", p)

        st.write("---")