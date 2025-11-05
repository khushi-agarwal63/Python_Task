import streamlit as st

if 'submitted' not in st.session_state:
    st.session_state.submitted = False

if not st.session_state.submitted:
    name = st.text_input("Please enter your name")
    email = st.text_input("Please enter your Email")
    mobile = st.text_input("Please enter your mobile no.")

    submit = st.button('Submit')

    if submit:
        if name and email and mobile:
            st.session_state.submitted = True
            st.session_state.name = name
            st.session_state.email = email
            st.session_state.mobile = mobile
        else:
            st.warning("Please fill all fields before submitting.")
else:
    success=st.success(f"Hello {st.session_state.name} , Welcome to out Portal . We have sent you an email on {st.session_state.email} with login details . you can login with your mobile no. {st.session_state.mobile}.")
    st.success("Welcome Abroad")

