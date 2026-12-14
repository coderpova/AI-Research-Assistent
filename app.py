import streamlit as st

# page configration
st.set_page_config(
    page_title=" AI Research Assistant",
    page_icon = "🔍"
)

# application heading
st.title("AI Research Assistant")

st.write("Research any Topic using AI Agent")


# user input 
user_input = st.text_input("Enter Your Reseach Topic")



# button
if st.button("Start Research"):
    if user_input:
        st.write(f"Your research Topic is: {user_input}")
    else:
        st.warning("Please Enter the Topic Frist")