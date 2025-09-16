import streamlit as st

if 'logged_in' not in st.session_state or not st.session_state['logged_in']:
    st.error("Anda harus login terlebih dahulu!")
    st.switch_page("login.py")

st.title("Halaman Profile")
st.write(f"Username saat ini: **{st.session_state['username']}**")

new_username = st.text_input("Ubah Username", st.session_state['username'])
new_password = st.text_input("Ubah Password", st.session_state['password'], type="password")

if st.button("Save"):
    st.session_state['username'] = new_username
    st.session_state['password'] = new_password
    st.switch_page("pages/home.py")
