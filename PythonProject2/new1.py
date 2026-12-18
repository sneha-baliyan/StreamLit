import streamlit as st
x= st.radio(
    label='Are you student?',
    options=['Yes','No'])
if x == 'Yes':
    st.write("student")
else:
    st.write("Not student")

st.title("Loan Approval App")

name = st.text_input("Name")

salary = st.number_input("Enter your Salary", min_value=0)

loan_amount = st.number_input("Enter Loan Amount", min_value=0)

if st.button("Check Loan Approval"):

    if name == "":
        st.warning("Please enter your name")

    elif salary >= 30000 and loan_amount <= salary * 10:
        st.success("Congratulations! Loan Approved")
        st.write("Applicant Name:", name)

    else:
        st.error("Sorry! Loan Rejected")
        st.write("Applicant Name:", name)