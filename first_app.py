import streamlit as slt


#Title
slt.write("Yay.. This is my first App")

#Header
slt.header("This is header")

#Subheader
slt.subheader("This is subheader")

if slt.checkbox("show/hide"):
    slt.text("Showing the widget")

# Radio Button
status=slt.radio("Select Gender:",('Male','Female'))

if (status=='Male'):
    slt.success("Male")
else:
    slt.success('Female')

##Button

if slt.button("Click me"):
    slt.success("Button Clicked")

## Square of a number
def sqr(num):
    return num*num

num = slt.number_input("Insert a number:")

if slt.button("Calculate Square of a number"):
    result=sqr(num)
    slt.text(result)
    #slt.success(num*num)