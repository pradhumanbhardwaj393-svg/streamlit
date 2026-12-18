import streamlit as st

st.title("Loan Approval Application")

name = st.text_input("Enter your name")
salary = st.number_input("Enter Monthly Salary", min_value=0)
age = st.number_input("Enter your Age", min_value=18, max_value=75)

Cibil_score = st.slider("Select Cibil Score", 300, 900, 650)

if st.button("Check Loan Approval"):

    if salary >= 25000 and age >= 18 and Cibil_score>= 650:

        loan = salary * 20

        st.success("Congratulations! Your Loan is Approved!")

        st.balloons()

    else:
        st.error("Sorry! Your Loan is Rejected.")

        if salary < 25000:
            st.warning("Minimum salary required is ₹25,000")

        if age < 18:
            st.warning("Minimum age required is 21")

        if Cibil_score < 650:
            st.warning("Credit score should be at least 650")