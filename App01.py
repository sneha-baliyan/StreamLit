
import streamlit as st

# App title
st.title("🧮 My Calculator")
st.write("Perform basic mathematical operations.")

# User inputs
num1 = st.number_input("Enter first number:", value=0.0)
num2 = st.number_input("Enter second number:", value=0.0)

# Select operation
operation = st.selectbox(
    "Select operation:",
    ["Addition (+)", "Subtraction (-)", "Multiplication (*)", "Division (/)"]
)

# Calculate button
if st.button("Calculate"):

    if operation == "Addition (+)":
        result = num1 + num2

    elif operation == "Subtraction (-)":
        result = num1 - num2

    elif operation == "Multiplication (*)":
        result = num1 * num2

    elif operation == "Division (/)":
        if num2 != 0:
            result = num1 / num2
        else:
            result = None
            st.error("Cannot divide by zero!")

    if result is not None:
        st.success(f"Result: {result}")
