import streamlit as st
import pandas as pd

# Page title
st.title("Student Performance Dashboard")
# Create sample data
# Suppose there are marks of 5 students over 3 tests
data = {
    "Test 1": [65, 70, 80, 75, 90],
    "Test 2": [68, 72, 78, 80, 92],
    "Test 3": [70, 75, 82, 85, 95]
}
df = pd.Data(data)
st.dataframe(df)
