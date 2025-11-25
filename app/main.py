import streamlit as st
import os
import pandas as pd
from dotenv import load_dotenv
from audiorecorder import audiorecorder

from app.config.models import DBConfig
from app.database.connector import DatabaseConnector
from app.transcriber.service import TranscriberService
from app.ai_agent.agent import AIAgent

st.set_page_config(page_title="Voice2SQL", layout="wide", page_icon="🎙️")
load_dotenv()

@st.cache_resource
def get_transcriber():
    return TranscriberService(model_size="small")

st.sidebar.title("🛠️ Configuration")

st.sidebar.subheader("🧠 AI Model (OpenRouter)")
ai_model = st.sidebar.selectbox(
    "Select Model",
    [
        "openai/gpt-3.5-turbo",         
        "openai/gpt-4o",                
        "meta-llama/llama-3-70b-instruct", 
        "mistralai/mixtral-8x7b-instruct"
    ],
    index=0
)

st.sidebar.markdown("---")

st.sidebar.subheader("🔌 Database Connection")
db_type = st.sidebar.selectbox("DB Type", ["sqlite", "postgresql", "mysql"])

if db_type == "sqlite":
    db_name = st.sidebar.text_input("DB File Name", "test_db")
    host = port = user = password = None
else:
    host = st.sidebar.text_input("Host", "localhost")
    port = st.sidebar.number_input("Port", value=5432)
    user = st.sidebar.text_input("User", "postgres")
    password = st.sidebar.text_input("Password", type="password")
    db_name = st.sidebar.text_input("Database Name", "mydb")

if st.sidebar.button("🔄 Connect to DB"):
    try:
        conf = DBConfig(
            db_type=db_type, host=host or "", port=port or 0, 
            user=user or "", password=password or "", db_name=db_name
        )
        connector = DatabaseConnector(conf)
        schema = connector.get_schema_summary()
        
        if "Error" in schema:
            st.sidebar.error(schema)
        else:
            st.session_state['db_connector'] = connector
            st.session_state['db_schema'] = schema
            st.sidebar.success("✅ Connected!")
            with st.sidebar.expander("View Schema"):
                st.code(schema)
                
    except Exception as e:
        st.sidebar.error(f"Connection Failed: {e}")

st.title("🎙️ Voice to SQL Agent")
st.markdown("### تحدث، وسأقوم باستخراج البيانات لك!")

if 'db_connector' not in st.session_state:
    st.warning("⚠️ Please connect to a database from the sidebar first.")
  
    st.info("💡 Don't have a DB? Select 'sqlite' and type 'dummy_sales' (we will create it below).")
else:
    st.success(f"🟢 Connected to: {db_type}")

col1, col2 = st.columns([1, 3])

with col1:
    st.subheader("1. Record Query")
    audio = audiorecorder("🎙️ Click to Record", "⏹️ Stop")

if len(audio) > 0:
    
    with col1:
        st.audio(audio.export().read())
    
    if st.button("🚀 Process Audio Query"):
        if 'db_connector' not in st.session_state:
            st.error("Please connect to Database first!")
        else:
            
            with st.spinner("🎧 Transcribing audio..."):
                transcriber = get_transcriber()
                text_query = transcriber.transcribe(audio.export().read())
            
            st.info(f"🗣️ **You said:** {text_query}")
            
            if text_query:
                api_key = os.getenv("OPENROUTER_API_KEY")
                if not api_key:
                    st.error("Missing OPENROUTER_API_KEY in .env")
                else:
                    with st.spinner(f"🧠 Generating SQL using {ai_model}..."):
                        agent = AIAgent(api_key)
                        sql_query = agent.generate_sql(
                            question=text_query, 
                            schema=st.session_state['db_schema'], 
                            db_type=db_type,
                            model=ai_model
                        )
                    
                    st.code(sql_query, language="sql")
                    
                    with st.spinner("📊 Executing Query..."):
                        result = st.session_state['db_connector'].execute_query(sql_query)
                        
                        st.subheader("📋 Results")
                        if isinstance(result, pd.DataFrame):
                            if result.empty:
                                st.warning("No results found.")
                            else:
                                st.dataframe(result)
                        else:
                            st.error(f"SQL Error: {result}")