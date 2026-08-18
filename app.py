import streamlit as st

st.title("Python variables and data types")

name = "Arun"
age = "20"
height = 5.6
student = True

st.header("Python variables")

st.write("Name", name)
st.write("Age", age)
st.write("Height", height)
st.write("Student", student)

st.header("Shopping example")

item = "Laptop"
price = 18000.82
quantity = 2

total = price * quantity

st.write("Item", item)
st.write("Price", price)
st.write("Quantity", quantity)
st.write("Total", total)

