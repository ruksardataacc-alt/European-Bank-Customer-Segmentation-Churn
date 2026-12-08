import streamlit as st
import pandas as pd
from pathlib import Path
st.set_page_config(page_title="EduPro Analytics", page_icon="📊", layout="wide")
DATA = Path(__file__).resolve().parent.parent / "data"
@st.cache_data
def load():
    users = pd.read_csv(DATA/"users.csv")
    courses = pd.read_csv(DATA/"courses.csv")
    teachers = pd.read_csv(DATA/"teachers.csv")
    tx = pd.read_csv(DATA/"transactions.csv", parse_dates=["TransactionDate"])
    return users, courses, teachers, tx
users, courses, teachers, tx = load()
st.title("EduPro Online Learning Platform – Analytics")
st.caption("Internship project | Users, courses, teachers and transaction analysis")
cats = st.sidebar.multiselect("Course category", sorted(courses.CourseCategory.dropna().unique()))
pays = st.sidebar.multiselect("Payment method", sorted(tx.PaymentMethod.dropna().unique()))
f = tx.merge(courses, on="CourseID", how="left")
if cats: f = f[f.CourseCategory.isin(cats)]
if pays: f = f[f.PaymentMethod.isin(pays)]
a,b,c,d = st.columns(4)
a.metric("Transactions", f"{len(f):,}")
b.metric("Transaction amount", f"{f.Amount.sum():,.2f}")
c.metric("Transacting users", f"{f.UserID.nunique():,}")
d.metric("Courses represented", f"{f.CourseID.nunique():,}")
left,right = st.columns(2)
with left:
    st.subheader("Monthly transaction amount")
    st.line_chart(f.assign(Month=f.TransactionDate.dt.to_period("M").astype(str)).groupby("Month").Amount.sum())
with right:
    st.subheader("Amount by course category")
    st.bar_chart(f.groupby("CourseCategory").Amount.sum().sort_values(ascending=False))
st.subheader("Payment method")
st.dataframe(f.groupby("PaymentMethod").agg(Transactions=("TransactionID","count"), Amount=("Amount","sum")), use_container_width=True)
st.subheader("Top courses")
st.dataframe(f.groupby("CourseName").agg(Transactions=("TransactionID","count"), Amount=("Amount","sum")).sort_values("Transactions", ascending=False).head(10), use_container_width=True)
st.caption("Amount is the sum of the supplied Amount field; zero-amount rows remain included in transaction counts.")
