import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# -----------------------
# SAFE COLUMN HELPER
# -----------------------
def safe_col(df, col):
    return df[col] if col in df.columns else None


# -----------------------
# DATABASE CONNECTION (SAFE)
# -----------------------
try:
    conn = sqlite3.connect("database/employees.db")
    df = pd.read_sql("SELECT * FROM employees", conn)

except sqlite3.OperationalError as e:
    st.error("❌ Database error: Table or file not found")
    st.text(str(e))
    st.stop()

except sqlite3.DatabaseError as e:
    st.error("❌ Database issue")
    st.text(str(e))
    st.stop()

except Exception as e:
    st.error("❌ Unexpected error")
    st.text(str(e))
    st.stop()


# -----------------------
# EMPTY DATA CHECK
# -----------------------
if df is None or df.empty:
    st.error("❌ No data found in database")
    st.stop()


# -----------------------
# TITLE
# -----------------------
st.title("📊 Employee ETL Dashboard")


# -----------------------
# SEARCH FILTER
# -----------------------
search = st.text_input("🔍 Search Employee Name")

if search:
    if "Name" in df.columns:
        df = df[df["Name"].str.contains(search, case=False, na=False)]
    else:
        st.warning("Name column not found")


# -----------------------
# CITY FILTER
# -----------------------
if "City" in df.columns and not df["City"].dropna().empty:
    cities = df["City"].dropna().unique()
    selected_city = st.selectbox("🏙️ Filter by City", ["All"] + list(cities))

    if selected_city != "All":
        df = df[df["City"] == selected_city]


# -----------------------
# KPI CARDS
# -----------------------
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Employees", len(df))

with col2:
    age = safe_col(df, "Age")
    st.metric("Average Age", round(age.mean(), 2) if age is not None else "N/A")

with col3:
    salary = safe_col(df, "Salary")
    st.metric("Average Salary", round(salary.mean(), 2) if salary is not None else "N/A")

with col4:
    city = safe_col(df, "City")
    st.metric("Cities", city.nunique() if city is not None else "N/A")


# -----------------------
# CHART 1: CITY DISTRIBUTION
# -----------------------
st.subheader("📊 Employees by City")

try:
    if "City" in df.columns:
        city_counts = df["City"].value_counts().reset_index()
        city_counts.columns = ["City", "Count"]

        fig1 = px.bar(city_counts, x="City", y="Count", title="Employees in Each City")
        st.plotly_chart(fig1)
except:
    st.warning("City chart could not be loaded")


# -----------------------
# CHART 2: SALARY DISTRIBUTION
# -----------------------
st.subheader("💰 Salary Distribution")

try:
    if "Salary" in df.columns:
        fig2 = px.histogram(df, x="Salary", nbins=10, title="Salary Distribution")
        st.plotly_chart(fig2)
except:
    st.warning("Salary chart could not be loaded")


# -----------------------
# DOWNLOAD CSV
# -----------------------
st.subheader("⬇️ Download Data")

csv = df.to_csv(index=False)

st.download_button(
    label="Download Employee Data as CSV",
    data=csv,
    file_name="cleaned_employees.csv",
    mime="text/csv"
)


# -----------------------
# DATA VALIDATION REPORT
# -----------------------
st.subheader("🧪 Data Validation Report")

issues = []

if df.isnull().sum().sum() > 0:
    issues.append("⚠️ Missing values found")

if "Salary" in df.columns and (df["Salary"] < 0).any():
    issues.append("❌ Negative salary values detected")

if "Age" in df.columns:
    if ((df["Age"] < 18) | (df["Age"] > 60)).any():
        issues.append("⚠️ Age out of valid range (18–60)")

if df.duplicated().any():
    issues.append("⚠️ Duplicate records found")

if len(issues) == 0:
    st.success("✅ No data quality issues found")
else:
    for issue in issues:
        st.warning(issue)


# -----------------------
# DATA QUALITY SCORE
# -----------------------
st.subheader("📊 Data Quality Score")

score = 100

missing = df.isnull().sum().sum()
score -= missing * 2

duplicates = df.duplicated().sum()
score -= duplicates * 5

if "Salary" in df.columns:
    negative_salary = (df["Salary"] < 0).sum()
    score -= negative_salary * 10

if "Age" in df.columns:
    invalid_age = ((df["Age"] < 18) | (df["Age"] > 60)).sum()
    score -= invalid_age * 5

score = max(score, 0)

st.metric("Dataset Health Score", f"{score}/100")

if score >= 80:
    st.success("🟢 Excellent Data Quality")
elif score >= 50:
    st.warning("🟡 Moderate Data Quality")
else:
    st.error("🔴 Poor Data Quality")


# -----------------------
# FINAL TABLE
# -----------------------
st.subheader("📋 Employee Data")
st.dataframe(df)