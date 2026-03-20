import streamlit as st
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine
import sqlite3
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# ---------------------------
# 🔹 Page Config
# ---------------------------
st.set_page_config(page_title="Production SQL Assistant", page_icon="🦜")
st.title("🦜 Production SQL Assistant")

# ---------------------------
# 🔹 Database Selection
# ---------------------------
LOCALDB = "USE_LOCALDB"
MYSQL = "USE_MYSQL"

radio_opt = [
    "Use SQLite3 Database - student.db",
    "Connect to your MySQL Database"
]

selected_opt = st.sidebar.radio(
    label="Choose the DB you want to chat with",
    options=radio_opt
)

if radio_opt.index(selected_opt) == 1:
    db_uri = MYSQL
    mysql_host = st.sidebar.text_input("MySQL Host")
    mysql_user = st.sidebar.text_input("MySQL User")
    mysql_password = st.sidebar.text_input("MySQL Password", type="password")
    mysql_db = st.sidebar.text_input("MySQL Database")
else:
    db_uri = LOCALDB

# 🔹 API Key
# ---------------------------
api_key = st.sidebar.text_input(" API Key", type="password")

if not api_key:
    st.info("Please add your API key")
    st.stop()

# 🔹 Initialize LLM
# ---------------------------
llm = ChatOpenAI(
    api_key=api_key,
    model="gpt-4.1",  # cheaper & sufficient for SQL
    temperature=0
)
# 🔹 Database Configuration
# ---------------------------
@st.cache_resource
def configure_db():
    if db_uri == LOCALDB:
        dbfilepath = (Path(__file__).parent / "realistic_chatbot_test.db").absolute()

        creator = lambda: sqlite3.connect(
            f"file:{dbfilepath}?mode=ro",
            uri=True
        )

        engine = create_engine("sqlite://", creator=creator)
        return engine

    elif db_uri == MYSQL:
        if not (mysql_host and mysql_user and mysql_password and mysql_db):
            st.error("Please provide all MySQL connection details.")
            st.stop()

        engine = create_engine(
            f"mysql+mysqlconnector://{mysql_user}:{mysql_password}@{mysql_host}/{mysql_db}"
        )
        return engine


engine = configure_db()

def load_schema(engine):
    schema = {}

    with engine.connect() as conn:
        tables = conn.exec_driver_sql(
            "SELECT name FROM sqlite_master WHERE type='table';"
        ).fetchall()

        for table in tables:
            table_name = table[0]

            columns = conn.exec_driver_sql(
                f"PRAGMA table_info({table_name});"
            ).fetchall()

            schema[table_name] = [col[1] for col in columns]

    return schema


db_schema = load_schema(engine)
def get_relevant_tables(user_query, schema):
    relevant = []
    query_lower = user_query.lower()

    for table in schema.keys():
        if table.lower() in query_lower:
            relevant.append(table)

    return relevant
# 🔹 Chat History
# ---------------------------
if "messages" not in st.session_state or st.sidebar.button("Clear message history"):
    st.session_state["messages"] = [
        {"role": "assistant", "content": "How can I help you?"}
    ]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])


# 🔹 User Input
# ---------------------------
user_query = st.chat_input("Ask anything from the database")

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    st.chat_message("user").write(user_query)
    #--------loading relevant database schema based on user query-------------------

    relevant_tables = get_relevant_tables(user_query, db_schema)
    schema_context = ""
    for table in relevant_tables:
        columns = ", ".join(db_schema[table])
        schema_context += f"\nTable: {table}\nColumns: {columns}\n"

    # ---------------------------
    # 🔹 SQL Generator Prompt
    # ---------------------------
    sql_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are an expert SQLite SQL generator.\n"
     f"{schema_context}\n"
     "Use ONLY the tables and columns listed above.\n"
     "Handle aggregations, counts, subqueries, and joins correctly.\n"
     "Do NOT include explanation.\n"
     "If the question is unclear, make a reasonable assumption and generate the best possible SQL.\n"
     "Never return an empty response.\n"
     "Do NOT wrap SQL in markdown.\n"
     "Do NOT include the word 'sql'.\n"
     "Output must start directly with SELECT.\n "
    ),
    ("human", "{question}")])

    # ---------------------------
    # 🔹 Explanation Prompt
    # ---------------------------
    explain_prompt = ChatPromptTemplate.from_messages([
        ("system",
         "You are a professional data analyst. "
         "Explain the SQL result clearly and highlight key insights. "
         "Be concise but informative."
        ),
        ("human",
         "User Question: {question}\n\n"
         "SQL Query: {sql}\n\n"
         "Result:\n{result}"
        )
    ])

    sql_chain = sql_prompt | llm
    explain_chain = explain_prompt | llm

    with st.chat_message("assistant"):

        # ---------------------------
        # 1️⃣ Generate SQL
        # ---------------------------
        sql_response = sql_chain.invoke({"question": user_query})
        sql_query = sql_response.content.strip().rstrip(";")

        import re
        # 1️⃣ Remove triple backticks completely
        raw_sql = re.sub(r"```.*?```", "", sql_query, flags=re.DOTALL)

        # 2️⃣ Remove standalone 'sql' label if present at beginning
        raw_sql = re.sub(r"^\s*sql\s*", "", raw_sql, flags=re.IGNORECASE)

        # 3️⃣ Strip whitespace
        raw_sql = raw_sql.strip()

        # 4️⃣ Extract first statement
        sql_query = raw_sql.split(";")[0].strip()

        if not sql_query:
            st.error("Generated SQL is empty.")
            st.stop()


        lower_sql = sql_query.lower()

        # 🔹 Block dangerous keywords
        forbidden_keywords = [
            "truncate", "delete", "drop",
            "update", "insert", "create"
        ]

        if any(keyword in lower_sql for keyword in forbidden_keywords):
            st.error("Modification queries are not allowed.")
            st.stop()

        # Ensure SQL is not empty
        if not sql_query.strip():
            st.error("Generated SQL is empty.")
            st.stop()

        # Only add LIMIT for SELECT queries
        if sql_query.lower().startswith("select") and "limit" not in sql_query.lower():
            sql_query += " LIMIT 50"

    

        st.subheader("Generated SQL")
        st.code(sql_query, language="sql")

        # ---------------------------
        # 2️⃣ Execute Query
        # ---------------------------
        try:
            df = pd.read_sql(sql_query, engine)
            st.subheader("Query Result")
            st.dataframe(df, use_container_width=True)

            if df.empty:
                explanation = "The query returned no results."
            else:
                # ---------------------------
                # 3️⃣ Generate Explanation
                # ---------------------------
                explanation_response = explain_chain.invoke({
                    "question": user_query,
                    "sql": sql_query,
                    "result": df.head(20).to_string(index=False)
                })

                explanation = explanation_response.content

                st.subheader("Explanation")
                st.write(explanation)

        except Exception as e:
            explanation = f"SQL Execution Error: {str(e)}"
            st.error(explanation)

        # Store assistant explanation
        st.session_state.messages.append(
            {"role": "assistant", "content": explanation}
        )
