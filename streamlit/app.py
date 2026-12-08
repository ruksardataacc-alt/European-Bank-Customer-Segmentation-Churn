import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import os

st.set_page_config(
    page_title="European Bank Analytics",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 European Banking Analytics")
st.subheader("Customer Segmentation & Churn Pattern Analysis")

# Load dataset
paths = [
    "data/European_Bank(1).csv",
    "../data/European_Bank(1).csv",
    "European_Bank(1).csv"
]

df = None
for path in paths:
    if os.path.exists(path):
        df = pd.read_csv(path)
        break

if df is None:
    uploaded = st.sidebar.file_uploader("Upload European Bank CSV", type=["csv"])
    if uploaded:
        df = pd.read_csv(uploaded)
    else:
        st.warning("Please upload the European banking CSV dataset.")
        st.stop()

# Overview
total = len(df)
exited = int(df["Exited"].sum())
churn = exited / total * 100

c1, c2, c3 = st.columns(3)
c1.metric("Total Customers", f"{total:,}")
c2.metric("Exited Customers", f"{exited:,}")
c3.metric("Churn Rate", f"{churn:.2f}%")

# Overall churn
st.header("1. Customer Churn Overview")
fig, ax = plt.subplots()
ax.bar(["Retained", "Exited"],
       [(df.Exited == 0).sum(), exited])
ax.set_ylabel("Number of Customers")
st.pyplot(fig)
plt.close(fig)

# Geography
st.header("2. Churn by Geography")
geo = df.groupby("Geography").Exited.mean() * 100
st.bar_chart(geo)

# Age groups
st.header("3. Churn by Age Group")
df["AgeGroup"] = pd.cut(
    df["Age"],
    [0, 25, 35, 45, 55, 65, 120],
    labels=["Under 25", "26-35", "36-45",
            "46-55", "56-65", "Above 65"]
)
age = df.groupby("AgeGroup", observed=False).Exited.mean() * 100
st.bar_chart(age)

# Product analysis
st.header("4. Churn by Number of Products")
products = df.groupby("NumOfProducts").Exited.mean() * 100
st.bar_chart(products)

# Activity analysis
st.header("5. Churn by Customer Activity")
activity = df.groupby("IsActiveMember").Exited.mean() * 100
activity.index = ["Inactive", "Active"]
st.bar_chart(activity)

# KMeans clustering
st.header("6. Customer Segmentation using K-Means")

numeric = [
    "CreditScore", "Age", "Tenure", "Balance",
    "NumOfProducts", "HasCrCard",
    "IsActiveMember", "EstimatedSalary"
]

categorical = ["Geography", "Gender"]

encoder = ColumnTransformer([
    ("num", StandardScaler(), numeric),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical)
])

X = encoder.fit_transform(df[numeric + categorical])

k = st.slider("Select number of customer segments", 2, 7, 3)

model = KMeans(n_clusters=k, random_state=42, n_init=10)
df["Segment"] = model.fit_predict(X)

score = silhouette_score(X, df["Segment"])
st.metric("Silhouette Score", f"{score:.3f}")

profile = df.groupby("Segment").agg(
    Customers=("Exited", "size"),
    Churn_Rate=("Exited", "mean"),
    Average_Age=("Age", "mean"),
    Average_Balance=("Balance", "mean"),
    Active_Rate=("IsActiveMember", "mean")
).reset_index()

st.dataframe(profile, use_container_width=True)

st.header("7. Business Recommendations")
st.markdown("""
- Investigate geographical differences in customer churn.
- Improve engagement with inactive customers.
- Review customer product preferences.
- Monitor customer retention regularly.
- Use customer segmentation to plan retention strategies.
""")

st.success("European Banking Customer Analytics Dashboard Loaded Successfully!")
