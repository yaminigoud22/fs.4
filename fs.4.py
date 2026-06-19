import streamlit as st
import sqlite3
import requests

# ----------------------------
# Database Connection
# ----------------------------
conn = sqlite3.connect("quotes.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS quote_history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quote TEXT,
    author TEXT
)
""")

conn.commit()

# ----------------------------
# Functions
# ----------------------------
def fetch_quote():
    url = "https://api.quotable.io/random"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            return data["content"], data["author"]
        else:
            return None, None
    except:
        return None, None


def save_quote(quote, author):
    cursor.execute(
        "INSERT INTO quote_history(quote, author) VALUES (?, ?)",
        (quote, author)
    )
    conn.commit()


def get_history():
    cursor.execute("SELECT * FROM quote_history ORDER BY id DESC")
    return cursor.fetchall()


# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(
    page_title="Quote Generator",
    page_icon="📖",
    layout="centered"
)

st.title("📖 Quote Generator with History")

st.write("Click the button to fetch a random inspirational quote.")

if st.button("🎲 Generate Quote"):

    quote, author = fetch_quote()

    if quote:

        save_quote(quote, author)

        st.success("Quote Generated!")

        st.markdown("## 💬 Quote")

        st.info(f'"{quote}"')

        st.write(f"**— {author}**")

    else:
        st.error("Unable to fetch quote.")

st.divider()

st.subheader("📜 Quote History")

history = get_history()

if history:

    for _, quote, author in history:

        with st.container(border=True):
            st.write(f"💬 *{quote}*")
            st.write(f"**Author:** {author}")

else:
    st.info("No quotes generated yet.")
