import streamlit as st

st.title("some basic command")

name= st.text_input("name")

if st.button("submit"):
   st.write("hello",name)