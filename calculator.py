import streamlit as st

st.title("Calculator")

number = st.number_input("Enter a number")
number2 = st.number_input("Enter another number")

operation = st.selectbox(
    label="Select Operation",
    options=["Add", "Subtract", "Multiply", "Divide"]
)

if st.button("Calculate"):
    if operation == "Add":
        result = number + number2
        st.success(result)
    elif operation == "Subtract":
        result = number - number2
        st.success(result)
    elif operation == "Multiply":
        result = number * number2
        st.success(result)
    elif operation == "Divide":
        if number2 != 0:
            result = number / number2
            st.success(result)
        else:
            st.error("Cannot divide by zero!")
    else:
        st.error("Operation Not Supported")