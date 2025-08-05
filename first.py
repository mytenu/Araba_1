import streamlit as st

st.title("Araba Web APP Login Page")
username= st.text_input("Enter your username")
password= st.text_input("Enter your password")

if st.button("Submit"):
    if username == "admin" and password == "1234":
        st.success("Access Granted")
    else:
        st.success("Denied!")