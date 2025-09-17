import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import analysis  #  our helper file

# -----------------------
# App Title
# -----------------------
st.title("📊 CORD-19 COVID-19 Research Dataset Explorer")
st.markdown("Explore the **CORD-19 metadata dataset** with interactive filters and visualizations.")

# -----------------------
# Load & Clean Data
# -----------------------
@st.cache_data
def load_and_prepare():
    df = analysis.load_data("metadata.csv")
    df = analysis.clean_data(df)
    return df

try:
    df = load_and_prepare()
except FileNotFoundError as e:
    st.error(str(e))
    st.stop()

# -----------------------
# Preview
# -----------------------
st.subheader("🔎 Dataset Preview")
st.write(df.head())
st.success(f"✅ Cleaned dataset: {df.shape[0]} rows, {df.shape[1]} columns.")

# -----------------------
# Sidebar Filters
# -----------------------
st.sidebar.header("📌 Filters")
year_filter = st.sidebar.selectbox("Select Year", options=["All"] + sorted(df['year'].dropna().unique().tolist()))
journal_filter = st.sidebar.selectbox("Select Journal", options=["All"] + df['journal'].unique().tolist())

filtered_df = df.copy()
if year_filter != "All":
    filtered_df = filtered_df[filtered_df['year'] == year_filter]
if journal_filter != "All":
    filtered_df = filtered_df[filtered_df['journal'] == journal_filter]

st.subheader("📊 Filtered Dataset Preview")
st.write(filtered_df.head())

# -----------------------
# Visualization 1: Publications Over Time
# -----------------------
st.subheader("📈 Publications Over Time")
pubs_per_year = analysis.get_publications_per_year(df)
plt.figure(figsize=(8, 4))
sns.lineplot(x="year", y="count", data=pubs_per_year, marker="o")
plt.title("Number of Publications Over Time")
plt.xlabel("Year")
plt.ylabel("Count")
st.pyplot(plt)

# -----------------------
# Visualization 2: Top Journals
# -----------------------
st.subheader("📊 Top 10 Journals by Publications")
top_journals = analysis.get_top_journals(df)
plt.figure(figsize=(8, 4))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis")
plt.title("Top 10 Journals by Publications")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
st.pyplot(plt)

# -----------------------
# Visualization 3: Histogram - Abstract Length
# -----------------------
st.subheader("📊 Distribution of Abstract Lengths")
plt.figure(figsize=(8, 4))
sns.histplot(df['abstract_length'], bins=50, color="teal")
plt.title("Distribution of Abstract Lengths (Word Count)")
plt.xlabel("Abstract Word Count")
plt.ylabel("Frequency")
st.pyplot(plt)

# -----------------------
# Visualization 4: Scatter Plot
# -----------------------
st.subheader("📊 Relationship Between Title Length and Abstract Length")
plt.figure(figsize=(8, 4))
sns.scatterplot(
    x="title_length", 
    y="abstract_length", 
    data=df.sample(2000, random_state=42), 
    alpha=0.5
)
plt.title("Title Length vs Abstract Length")
plt.xlabel("Title Word Count")
plt.ylabel("Abstract Word Count")
st.pyplot(plt)

# -----------------------
# Findings
# -----------------------
st.subheader("📝 Key Observations")
st.markdown("""
- Research publications surged dramatically after **2020**, aligning with the COVID-19 outbreak.  
- Certain journals (like **medRxiv**, **bioRxiv**, and **The Lancet**) published the majority of COVID-19 papers.  
- Most abstracts fall in the range of **100–300 words**.  
- Papers with longer abstracts often also have longer titles, but the correlation is weak.  
""")
