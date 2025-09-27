import streamlit as st
import pandas as pd

def generate_arithmetic_sequence(first_term, common_diff, num_terms):
    return [first_term + i * common_diff for i in range(num_terms)]

# Streamlit app
st.title("Arithmetic Sequence Generator")

st.write("This app generates the terms of an arithmetic sequence.")

# User inputs
first_term = st.number_input("Enter the first term (a₁):", value=1)
common_diff = st.number_input("Enter the common difference (d):", value=1)
num_terms = st.number_input("Enter the number of terms (n):", min_value=1, value=10)

# Generate sequence
if st.button("Generate Sequence"):
    sequence = generate_arithmetic_sequence(first_term, common_diff, num_terms)
    st.write("### Arithmetic Sequence:")
    st.write(sequence)

    # Prepare DataFrame for download
    df = pd.DataFrame({"Term": range(1, num_terms + 1), "Value": sequence})

    # CSV download button
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download sequence as CSV",
        data=csv,
        file_name="arithmetic_sequence.csv",
        mime="text/csv",
    )
