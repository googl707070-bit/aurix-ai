import os
import streamlit as st
from google import genai

st.set_page_config(page_title="NEXORA AI", page_icon="✨")

st.title("✨ NEXORA AI")
st.subheader("مساعدك الذكي")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None

idea = st.text_area("اكتب فكرتك هنا")

if st.button("تحليل الفكرة"):
    if not api_key:
        st.error("أضف مفتاح Gemini API")
    elif not idea.strip():
        st.warning("اكتب فكرتك أولاً")
    else:
        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=idea
            )
            st.write(response.text)
        except Exception as e:
            st.error(str(e))
