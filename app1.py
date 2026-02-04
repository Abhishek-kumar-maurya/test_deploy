import streamlit as st

st.title("basic calculator")

num1 = st.number_input("enter first number")
num2 = st.number_input("enter second number")
operator = st.selectbox("select operator", ["add", "subtract", "multiply", "divide"])       

if st.button("calculate"):
    if operator == "add":
        result = num1 + num2
        st.write("result:", result)
    elif operator == "subtract":
        result = num1 - num2
        st.write("result :", result)

    elif operator == "multiply":
        result = num1 * num2
        st.write("result :", result)

    elif operator == "divide":
       if num2 != 0 :
           result = num1 / num2
           st.write("result :", result)
       else:
           st.error("error: cannot divide by zero")