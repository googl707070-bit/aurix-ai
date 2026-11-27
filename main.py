
import os
import streamlit as st
from google import genai

st.set_page_config(page_title="NEXORA AI | Premium",page_icon="✦",layout="wide")

if "messages" not in st.session_state:
    st.session_state.messages=[]

if "api_key" not in st.session_state:
    st.session_state.api_key=os.getenv("GEMINI_API_KEY","")

st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800;900&display=swap');

        :root {
        --bg:#080b14;
        --panel:#101725;
        --gold:#d9b56d;
        --gold2:#f5dda0;
        --muted:#929db1;
        --border:rgba(217,181,109,.19);
        }

        html,body,[class*="css"] {
        font-family:'Cairo',sans-serif!important;
        }

        .stApp {
        background:
        radial-gradient(ellipse at 15% 5%,rgba(30,64,120,.23),transparent 42%),
        radial-gradient(ellipse at 90% 80%,rgba(112,75,36,.12),transparent 40%),
        var(--bg);
        color:#f8fafc;
        }

        header[data-testid="stHeader"] {
        background:transparent;
        }

        .block-container {
        max-width:1250px;
        padding-top:2rem;
        padding-bottom:3rem;
        }

        section[data-testid="stSidebar"] {
        background:linear-gradient(180deg,#101827,#0a101c);
        border-left:1px solid var(--border);
        }

        section[data-testid="stSidebar"] * {
        color:#e9edf5;
        }

        .brand {
        text-align:center;
        padding:25px 10px;
        border:1px solid var(--border);
        border-radius:20px;
        background:linear-gradient(145deg,#18243a,#101522);
        margin-bottom:24px;
        }

        .brand-icon {
        font-size:38px;
        color:var(--gold2);
        }

        .brand h2 {
        font-size:25px;
        font-weight:900;
        letter-spacing:2px;
        background:linear-gradient(90deg,#fff1c9,#c69b52);
        -webkit-background-clip:text;
        -webkit-text-fill-color:transparent;
        margin:5px 0;
        }

        .brand p {
        color:var(--muted);
        font-size:12px;
        margin:0;
        }

        .hero {
        position:relative;
        overflow:hidden;
        padding:55px 25px;
        text-align:center;
        border:1px solid rgba(217,181,109,.32);
        border-radius:27px;
        background:
        radial-gradient(circle at 50% 0%,rgba(217,181,109,.19),transparent 55%),
        linear-gradient(140deg,#17243a,#101725 65%,#171b2b);
        box-shadow:0 20px 70px rgba(0,0,0,.32);
        margin-bottom:30px;
        }

        .hero-label {
        display:inline-block;
        padding:7px 17px;
        border:1px solid rgba(245,221,160,.35);
        border-radius:50px;
        color:var(--gold2);
        font-size:12px;
        letter-spacing:2px;
        margin-bottom:16px;
        }

        .hero h1 {
        font-size:clamp(36px,6vw,65px);
        font-weight:900;
        line-height:1.3;
        margin:0;
        background:linear-gradient(90deg,#fff,#e9ca88,#fff2cf);
        -webkit-background-clip:text;
        -webkit-text-fill-color:transparent;
        }

        .hero p {
        color:#bdc8d9;
        font-size:16px;
        margin-top:14px;
        }

        .section-title {
        font-size:21px;
        font-weight:800;
        color:#f5dda0;
        margin:25px 0 15px;
        }

        .feature {
        height:100%;
        min-height:145px;
        padding:22px;
        border:1px solid var(--border);
        border-radius:19px;
        background:linear-gradient(145deg,#151f30,#0e1521);
        transition:all .25s ease;
        }

        .feature:hover {
        border-color:var(--gold);
        transform:translateY(-4px);
        box-shadow:0 12px 35px #0005;
        }

        .feature-icon {
        font-size:27px;
        margin-bottom:10px;
        }

        .feature h3 {
        font-size:16px;
        font-weight:800;
        color:#f4d99f;
        margin:0 0 7px;
        }

        .feature p {
        font-size:12px;
        color:var(--muted);
        margin:0;
        }

        .status {
        display:flex;
        align-items:center;
        gap:8px;
        padding:12px 15px;
        background:#152438;
        border:1px solid var(--border);
        border-radius:13px;
        color:#dce8f6;
        font-size:12px;
        margin-top:18px;
        }

        .dot {
        width:8px;
        height:8px;
        background:#49d9a1;
        border-radius:50%;
        box-shadow:0 0 12px #49d9a1;
        }

        .stChatMessage {
        background:linear-gradient(145deg,#151f30,#101725);
        border:1px solid var(--border);
        border-radius:18px;
        padding:16px;
        margin-bottom:13px;
        }

        .stChatInput textarea {
        background:#121c2b!important;
        color:white!important;
        border:1px solid rgba(217,181,109,.3)!important;
        border-radius:17px!important;
        }

        .stChatInput textarea:focus {
        border-color:var(--gold)!important;
        }

        .stButton button {
        width:100%;
        border:1px solid rgba(217,181,109,.4);
        border-radius:13px;
        background:linear-gradient(110deg,#b88b43,#e7ca88);
        color:#101522;
        font-family:'Cairo',sans-serif;
        font-weight:800;
        transition:all .2s ease;
        }

        .stButton button:hover {
        border-color:#fff0c4;
        color:#080b14;
        box-shadow:0 5px 25px #c49a5040;
        }

        div[data-testid="stTextInput"] input {
        background:#111a29;
        color:white;
        border:1px solid var(--border);
        border-radius:12px;
        }

        hr {
        border-color:var(--border);
        }

        .footer {
        text-align:center;
        padding:28px 10px;
        color:#8792a6;
        font-size:12px;
        border-top:1px solid var(--border);
        margin-top:40px;
        }

        .footer span {
        color:var(--gold2);
        }

        @media(max-width:700px) {
        .hero {padding:38px 15px}
        .hero p {font-size:13px}
        .block-container {padding-left:13px;padding-right:13px}
        }
        </style>
""",unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div class="brand">
        <div class="brand-icon">✦</div>
        <h2>NEXORA AI</h2>
        <p>THE NEXT GENERATION OF INTELLIGENCE</p>
    </div>
    """,unsafe_allow_html=True)

    st.markdown("### ⚙️ الإعدادات")
    api_key = st.text_input(
        "مفتاح Gemini API",
        value=st.session_state.api_key,
        type="password",
        placeholder="أدخل مفتاح API",
    )
    if api_key:
        st.session_state.api_key = api_key

    st.divider()
    st.markdown("### ✨ مركز التحكم")
    st.caption("منصة الذكاء الاصطناعي الخاصة بك")
    if st.button("＋ محادثة جديدة"):
        st.session_state.messages = []
        st.rerun()

    if st.button("🗑️ مسح المحادثة"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("""
    <div class="status">
        <span class="dot"></span>
        النظام جاهز لاستقبال طلباتك
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="hero-label">✦ PREMIUM INTELLIGENCE ✦</div>
    <h1>NEXORA AI</h1>
    <p>اكتشف جيلاً جديداً من الذكاء الاصطناعي<br>حيث تتحول أفكارك إلى إنجازات.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">✦ اكتشف إمكانيات NEXORA</div>', unsafe_allow_html=True)

if not st.session_state.messages:
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div class="feature">
            <div class="feature-icon">🧠</div>
            <h3>ذكاء متطور</h3>
            <p>إجابات ذكية وتحليل للأفكار والأسئلة.</p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="feature">
            <div class="feature-icon">💻</div>
            <h3>عالم البرمجة</h3>
            <p>مساعدة في كتابة الأكواد وحل المشكلات.</p>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="feature">
            <div class="feature-icon">🚀</div>
            <h3>إبداع بلا حدود</h3>
            <p>أفكار ومحتوى ومشاريع مبتكرة.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">✦ ابدأ رحلتك الآن</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="section-title">✦ مساحة المحادثة الذكية</div>', unsafe_allow_html=True)
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

prompt = st.chat_input("✦ اكتب سؤالك ودع NEXORA يتولى الباقي...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        if not st.session_state.api_key:
            answer = "⚠️ أدخل مفتاح Gemini API من الإعدادات الجانبية أولاً."
            st.warning(answer)
        else:
            try:
                client = genai.Client(api_key=st.session_state.api_key)
                conversation = (
                    "أنت NEXORA AI، مساعد عربي احترافي وذكي. أجب باللغة العربية "
                    "بوضوح واحترافية، واستخدم التنسيق المناسب عند الحاجة.\n\n"
                )
                for item in st.session_state.messages:
                    role = "المستخدم" if item["role"] == "user" else "NEXORA AI"
                    conversation += f"{role}: {item['content']}\n\n"

                with st.spinner("✦ NEXORA AI يعالج طلبك..."):
                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=conversation,
                    )
                    answer = response.text or "تعذر إنشاء الإجابة."

                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                answer = "حدث خطأ في الاتصال: " + str(e)
                st.error(answer)
