import string
import streamlit as st

# Page config
st.set_page_config(page_title="Password Strength Checker", page_icon="🔐")

# Load common passwords
@st.cache_data
def load_common_passwords(file_path):
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return set(line.strip() for line in f)
    except FileNotFoundError:
        return set()

# Convert seconds to readable time
def convert_time(seconds):
    minutes = seconds / 60
    hours = minutes / 60
    days = hours / 24
    years = days / 365

    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif minutes < 60:
        return f"{minutes:.2f} minutes"
    elif hours < 24:
        return f"{hours:.2f} hours"
    elif days < 365:
        return f"{days:.2f} days"
    else:
        return f"{years:.2f} years"

# Load dataset
common_passwords = load_common_passwords("xato-net-10-million-passwords-100.txt")

# UI
st.title("🔐 Password Strength Checker")
st.markdown("Check how strong your password is!")

password = st.text_input("Enter your password:", type="password")

if password:
    st.markdown("### 📊 Password Analysis")

    # Common password check
    if password in common_passwords:
        st.error("❌ This password exists in a common password dataset!")
        st.error("⚡ Estimated time to crack: **Instantly!!**")
        st.stop()

    # Length check
    if len(password) < 8:
        st.error("❌ Password too short - minimum 8 characters required!")
        st.stop()

    # Score checks
    score = 0
    charset_size = 0

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    score += 1
    st.success("✅ Good password length")

    if any(c.islower() for c in password):
        score += 1
        charset_size += len(lowercase)
        st.success("✅ Contains Lowercase Characters")

    if any(c.isupper() for c in password):
        score += 1
        charset_size += len(uppercase)
        st.success("✅ Contains Uppercase Characters")

    if any(c.isdigit() for c in password):
        score += 1
        charset_size += len(digits)
        st.success("✅ Contains Numbers")

    if any(c in symbols for c in password):
        score += 1
        charset_size += len(symbols)
        st.success("✅ Contains Special Characters")

    if charset_size == 0:
        charset_size = 26

    # Crack time
    combinations = charset_size ** len(password)
    seconds = combinations / 1_000_000_000

    # Strength result
    st.markdown("### 🛡️ Strength Result")

    if score <= 1:
        st.error("🔴 Weak Password")
        st.progress(20)
    elif score == 2:
        st.warning("🟡 Fair Password")
        st.progress(40)
    elif score == 3:
        st.warning("🟠 Medium Password")
        st.progress(60)
    elif score == 4:
        st.info("🔵 Strong Password")
        st.progress(80)
    else:
        st.success("🟢 Very Strong Password")
        st.progress(100)

    st.info(f"⏱️ Estimated time to crack: **{convert_time(seconds)}**")