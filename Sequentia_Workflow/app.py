import streamlit as st
from Sequentia_Workflow.project import app

st.set_page_config(
    page_title="Agentic AI Pipeline",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#0f172a,#111827,#020617);
color:white;
}

.main-title{
font-size:55px;
font-weight:800;
text-align:center;
margin-top:10px;
margin-bottom:0px;
background:linear-gradient(90deg,#38bdf8,#8b5cf6,#ec4899);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
}

.subtitle{
text-align:center;
font-size:20px;
color:#CBD5E1;
margin-bottom:40px;
}

.block{
background:rgba(255,255,255,0.08);
padding:30px;
border-radius:20px;
backdrop-filter:blur(20px);
border:1px solid rgba(255,255,255,.15);
}

textarea{
font-size:18px !important;
}

.stButton>button{
width:100%;
height:60px;
border-radius:15px;
font-size:20px;
font-weight:bold;
background:linear-gradient(90deg,#3B82F6,#8B5CF6);
color:white;
border:none;
transition:.3s;
}

.stButton>button:hover{
transform:scale(1.02);
}

.result-box{
background:#111827;
padding:20px;
border-radius:15px;
border:1px solid #374151;
font-size:18px;
color:white;
line-height:1.8;
}

.metric{
background:#1e293b;
padding:20px;
border-radius:15px;
text-align:center;
}

</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🤖 Agentic AI Pipeline</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Editor → Script Writer → Hinglish Translator using LangGraph + Groq</div>', unsafe_allow_html=True)

col1,col2,col3=st.columns(3)

with col1:
    st.markdown("""
    <div class="metric">
    <h3>📝 Editor</h3>
    Grammar Correction
    </div>
    """,unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric">
    <h3>🎬 Scriptwriter</h3>
    YouTube Script
    </div>
    """,unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric">
    <h3>🇮🇳 Translator</h3>
    Hinglish Output
    </div>
    """,unsafe_allow_html=True)

st.write("")

st.markdown('<div class="block">',unsafe_allow_html=True)

text=st.text_area(
    "Enter your content",
    height=250,
    placeholder="Write anything here..."
)

run=st.button("🚀 Generate")

st.markdown("</div>",unsafe_allow_html=True)

if run:

    if text.strip()=="":

        st.warning("Please enter some text.")

    else:

        with st.spinner("Running AI Agents..."):

            result=app.invoke({
                "raw_input":text
            })

        st.success("Pipeline Completed Successfully")

        tab1,tab2,tab3=st.tabs([
            "📝 Edited",
            "🎬 Script",
            "🇮🇳 Hinglish"
        ])

        with tab1:
            st.markdown(
                f"""
                <div class="result-box">
                {result["edited_text"]}
                </div>
                """,
                unsafe_allow_html=True
            )

        with tab2:
            st.markdown(
                f"""
                <div class="result-box">
                {result["script_text"]}
                </div>
                """,
                unsafe_allow_html=True
            )

        with tab3:
            st.markdown(
                f"""
                <div class="result-box">
                {result["final_output"]}
                </div>
                """,
                unsafe_allow_html=True
            )