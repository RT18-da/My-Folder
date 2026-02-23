import streamlit as st

st.title("Channel payout Calculator")

col1, col2, col3 = st.columns(3)

with col1:
     num1 = st.number_input("Enter Loan Amount", value=0.0)

with col2:
     num2 = st.number_input("Enter Received Rate", value=0.0)

with col3:
     num3 = st.number_input("Enter Channel Payout Rate", value=0.0)

submitted = st.button("Calculate Channel Payout")

if submitted:
    # Calculation happens here
    x = (num1 * num2 * 0.01 * num3 * 0.01 * 0.98)
    
    # MOVE THIS LINE INSIDE THE IF BLOCK
    st.success(f"Congratulations Dear channel partner, you will get the payout of **{x:,.2f}** Rs.")

    st.info("Developed by Rahul Thonvar (All rights reserved by Shubham Mishra and Prem Verma)")
    