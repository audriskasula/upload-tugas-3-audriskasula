import streamlit as st

if 'username' not in st.session_state:
    st.session_state['username'] = "admin"
if 'password' not in st.session_state:
    st.session_state['password'] = "password"
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

st.title("Halaman Login")
st.write("Masukkan kredensial Anda untuk masuk.")

username_input = st.text_input("Username")
password_input = st.text_input("Password", type="password")

if st.button("Login"):
    if username_input == st.session_state['username'] and password_input == st.session_state['password']:
        st.session_state['logged_in'] = True
        st.switch_page("pages/home.py")
    else:
        st.error("Login gagal. Silakan coba lagi.")
