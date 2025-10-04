import streamlit as st
import pandas as pd
import pickle  

model = pickle.load(open("loan_model.pkl", "rb"))
st.title("Loan Default Prediction")
employed = st.number_input("Employed (0=No, 1=Yes)", 0, 1)
bank_balance = st.number_input("Bank Balance", 0.0)
annual_salary = st.number_input("Annual Salary", 0.0)
if st.button("Predict"):
    input_data = pd.DataFrame([[employed, bank_balance, annual_salary]],
                              columns=['Employed', 'Bank Balance', 'Annual Salary'])
    prediction = model.predict(input_data)[0]
    
    if prediction == 0:
        st.success("The customer is unlikely to default.")
    else:
        st.error("Warning! The customer is likely to default.")
