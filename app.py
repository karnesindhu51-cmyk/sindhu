import streamlit as st

st.title("Medical Prescription App")

# Patient info
name = st.text_input("Enter patient name:")
age = st.number_input("Enter patient age:", min_value=0, max_value=120, step=1)

st.write("---")

# Medicines input
st.subheader("Add Medicines")

medicines = []

with st.form(key='medicine_form'):
    med_name = st.text_input("Medicine Name")
    dosage = st.text_input("Dosage (e.g. 500mg)")
    frequency = st.text_input("Frequency (e.g. twice a day)")
    submitted = st.form_submit_button("Add Medicine")
    
    if submitted:
        if med_name and dosage and frequency:
            medicines.append({
                "name": med_name,
                "dosage": dosage,
                "frequency": frequency
            })
            st.success(f"Added medicine: {med_name}")
        else:
            st.error("Please fill all medicine fields.")

# Display prescription
if st.button("Show Prescription"):
    if not name:
        st.error("Please enter patient name.")
    elif not medicines:
        st.error("No medicines added.")
    else:
        st.write(f"### Prescription for {name} (Age: {age})")
        for i, med in enumerate(medicines, start=1):
            st.write(f"{i}. {med['name']} — {med['dosage']} — {med['frequency']}")

