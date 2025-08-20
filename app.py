import streamlit as st
import pandas as pd

# ====== LOAD CUSTOM CSS ======
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("style.css")

# ====== APP TITLE ======
st.markdown("<h1 style='text-align: center; color: white;'>📊 TikTok Engagement Rate Calculator</h1>", unsafe_allow_html=True)

# ====== INPUT FORM ======
with st.form("er_form"):
    username = st.text_input("Username")
    followers = st.number_input("Followers", min_value=1, step=1)
    likes = st.number_input("Likes", min_value=0, step=1)
    comments = st.number_input("Comments", min_value=0, step=1)
    shares = st.number_input("Shares", min_value=0, step=1)

    hitung = st.form_submit_button("🔍 Hitung ER")

if hitung:
    er = ((likes + comments + shares) / followers) * 100
    st.success(f"✨ Engagement Rate untuk **{username}** adalah **{er:.2f}%**")

    # Simpan history ke session
    if "data" not in st.session_state:
        st.session_state["data"] = []

    st.session_state["data"].append({
        "Username": username,
        "Followers": followers,
        "Likes": likes,
        "Comments": comments,
        "Shares": shares,
        "ER (%)": er
    })

# ====== HISTORY TABLE ======
if "data" in st.session_state and st.session_state["data"]:
    df = pd.DataFrame(st.session_state["data"])
    st.markdown("### 📌 History Data")
    st.dataframe(df, use_container_width=True)

    # Download as CSV
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="⬇️ Download CSV",
        data=csv,
        file_name="engagement_rate_history.csv",
        mime="text/csv",
    )
