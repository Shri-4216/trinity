import streamlit as st
st.title("hey doll")

age= st.slider("enter ur age",0,100,25)
city = st.selectbox("your city",["delhi","mumbai","pune"])
if st.button("show details"):
   st.write("age", age)
   st.write("city", city)