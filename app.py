import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# =========================
# Load Data
# =========================
@st.cache_data
def load_data():
    df = pd.read_csv("C:/Users/PC/OneDrive/Documents/week-8-python/metadata_cleaned.csv")
    return df

df = load_data()

# =========================
# Layout
# =========================
st.title("CORD-19 Metadata Explorer")
st.write("""
This Streamlit app allows you to explore COVID-19 research papers from the CORD-19 dataset.  
Use the filters in the sidebar to interact with the data.
""")

# =========================
# Sidebar Filters
# =========================
st.sidebar.header("Filters")

# Year filter
years = sorted(df['year'].dropna().unique())
selected_year = st.sidebar.selectbox("Select Year", options=[None] + years)

# Journal filter
journals = df['journal'].dropna().unique()
selected_journal = st.sidebar.selectbox("Select Journal", options=[None] + list(journals))

# Filter dataset
filtered_df = df.copy()
if selected_year is not None:
    filtered_df = filtered_df[filtered_df['year'] == selected_year]
if selected_journal is not None:
    filtered_df = filtered_df[filtered_df['journal'] == selected_journal]

# =========================
# Data Sample
# =========================
st.subheader("Sample Data")
st.write(filtered_df[['title', 'authors', 'journal', 'year']].head(20))

# =========================
# Visualizations
# =========================

# Publications over time
st.subheader("Publications Over Time")
papers_by_year = df['year'].value_counts().sort_index()

fig, ax = plt.subplots(figsize=(8,4))
sns.lineplot(x=papers_by_year.index, y=papers_by_year.values, marker="o", ax=ax)
ax.set_title("Number of Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Count of Papers")
st.pyplot(fig)

# Top Journals
st.subheader("Top 10 Journals")
top_journals = df['journal'].value_counts().head(10)

fig, ax = plt.subplots(figsize=(8,6))
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax)
ax.set_title("Top Journals Publishing COVID-19 Research")
ax.set_xlabel("Number of Papers")
st.pyplot(fig)

# Word Cloud
st.subheader("Word Cloud of Titles")
all_titles = " ".join(df['title'].astype(str))
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)

fig, ax = plt.subplots(figsize=(10,5))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# Sources
st.subheader("Top Sources")
fig, ax = plt.subplots(figsize=(8,6))
sns.countplot(y=df['source_x'], order=df['source_x'].value_counts().index[:10], ax=ax)
ax.set_title("Top 10 Sources of Papers")
st.pyplot(fig)
