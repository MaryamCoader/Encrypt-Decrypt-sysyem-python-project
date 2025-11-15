import streamlit as st
import os
from cryptography.fernet import Fernet

# --- Generate or load a key ---
KEY_FILE = "secret.key"

def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)

def load_key():
    if not os.path.exists(KEY_FILE):
        generate_key()
    return open(KEY_FILE, "rb").read()

# --- Encrypt/Decrypt Functions ---
def encrypt_message(message, key):
    return Fernet(key).encrypt(message.encode()).decode()

def decrypt_message(token, key):
    return Fernet(key).decrypt(token.encode()).decode()

# --- Streamlit UI ---
st.set_page_config(page_title="🔐 Secure Data Encryption", layout="centered")
st.title("🔐 Secure Data Encryption System")

mode = st.radio("Select Mode", ["Encrypt", "Decrypt"])

key = load_key()

if mode == "Encrypt":
    st.subheader("🔒 Encrypt Your Message")
    message = st.text_input("Enter message to encrypt")
    if st.button("Encrypt"):
        if message:
            encrypted = encrypt_message(message, key)
            st.success(f"Encrypted Text:\n{encrypted}")
        else:
            st.warning("Please enter a message.")

elif mode == "Decrypt":
    st.subheader("🔓 Decrypt Your Message")
    token = st.text_input("Enter encrypted text")
    if st.button("Decrypt"):
        try:
            decrypted = decrypt_message(token, key)
            st.success(f"Original Message:\n{decrypted}")
        except Exception:
            st.error("Invalid encrypted text or key.")
