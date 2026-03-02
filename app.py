import streamlit as st
import sqlite3
import pandas as pd

conn = sqlite3.connect("cloud_usage.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS cloud(
id INTEGER PRIMARY KEY AUTOINCREMENT,
vm_name TEXT,
cpu_usage REAL,
storage_gb REAL,
cost_per_gb REAL
)
""")
conn.commit()

st.title("☁ Cloud Resource Usage Tracker")

menu = st.sidebar.selectbox("Menu", ["Add VM Usage", "View Usage"])

if menu == "Add VM Usage":
    vm = st.text_input("VM Name")
    cpu = st.number_input("CPU Usage %", 0.0, 100.0)
    storage = st.number_input("Storage Used (GB)", 0.0)
    cost = st.number_input("Cost per GB", 0.0)

    if st.button("Save"):
        cursor.execute("INSERT INTO cloud(vm_name,cpu_usage,storage_gb,cost_per_gb) VALUES(?,?,?,?)",
                       (vm, cpu, storage, cost))
        conn.commit()
        st.success("Data Saved!")

elif menu == "View Usage":
    df = pd.read_sql_query("SELECT * FROM cloud", conn)
    st.dataframe(df)

    if not df.empty:
        df["Total Cost"] = df["storage_gb"] * df["cost_per_gb"]
        st.metric("Total Cloud Cost", df["Total Cost"].sum())
