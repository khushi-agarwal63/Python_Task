import streamlit as st


# st.header("This is heading")
# st.subheader("This is subheader")
# st.text("This is sa simple text")
# st.markdown("**this is bold**")
# st.markdown("#this is bold")
# name=st.text_input("please enter your name")
# fname=st.text_input("please enter your father name")
# data=st.text_area("Enter Data Here")
# # print(data)
# name=st.number_input("please enter your age")
# gender=st.selectbox("Please select your gender" ,["Female","male"])

skills=st.multiselect('please select your skills',['python','c++','c','html'])
gender=st.radio('please select gender',['female','male'])
data=st.checkbox('Agree to accept our user policy')
slide=st.slider("please select your budget",10,3000)

data1=st.button('submit')
if(data1):
    data2=st.success('your form submitted successfully')
