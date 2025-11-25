import streamlit as st

st.title("This is title")

st.header("This is header")

st.subheader("This is sub header")

st.text("This is text")

st.markdown("### This is markdown")

st.success("Success")

st.info("Info")

st.warning("warning")

st.error("Error")

exp = ZeroDivisionError("Trying to divide by Zero")

st.exception(exp)

st.write("Text with write")
 
# Writing python inbuilt function range()
st.write(range(10))


from PIL import Image
img = Image.open("streamlit.png")
 
# display image using streamlit
# width is used to set the width of an image
st.image(img, width=200)


if st.checkbox("Show/Hide"):
    # display the text if the checkbox returns True value
    st.text("Showing the widget")

st.checkbox("check")


status = st.radio("Select Gender: ", ('Male', 'Female'))
 
# st.title(status)
# conditional statement to print 
# Male if male is selected else print female
# show the result using the success function
if (status == 'Male'):
    st.success("Male")
else:
    st.success("Female")



hobby = st.selectbox("Hobbies: ",
                     ['Dancing', 'Reading', 'Sports'])
 
# print the selected hobby
st.write("Your hobby is: ", hobby)


hobbies = st.multiselect("Hobbies: ",
                         ['Dancing', 'Reading', 'Sports'])
 
# write the selected options
st.write("You selected", len(hobbies), hobbies, 'hobbies')


st.button("Click me for no reason")
 

# Create a button, that when clicked, shows a text
if(st.button("About")):
    st.text("Welcome To World of Generative AI!!!")


name = st.text_input("Enter Your name", "Type Here ...")
 
# display the name when the submit button is clicked
# .title() is used to get the input text string
if(st.button('Submit')):
    result = name.title()
    st.success(result)


level = st.slider("Select the level", 1, 10)
 
# print the level
# format() is used to print value 
# of a variable at a specific position
st.text('Selected: {}'.format(level))