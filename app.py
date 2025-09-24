import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="CORD-19 Metadata Explorer", layout="wide")

# Title
st.title("CORD-19 Metadata Explorer")
st.markdown("Explore COVID-19 research trends using the CORD-19 metadata dataset.")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df.dropna(subset=['title', 'abstract', 'publish_time'], inplace=True)
    df['year'] = df['publish_time'].dt.year
    return df

df = load_data()

# Dataset preview
st.subheader("Dataset Preview")
st.dataframe(df[['title', 'abstract', 'publish_time', 'authors', 'journal']].head(10))

# Publication trend
st.subheader("Publication Trend Over Time")
year_counts = df['year'].value_counts().sort_index()
st.bar_chart(year_counts)

# Top journals
st.subheader("Top Journals by Paper Count")
top_journals = df['journal'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax)
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
st.pyplot(fig)

# Keyword search
st.subheader("Search Papers by Keyword")
keyword = st.text_input("Enter a keyword (e.g., vaccine, transmission, AI)")
if keyword:
    results = df[df['abstract'].str.contains(keyword, case=False, na=False)]
    st.write(f"Found {len(results)} papers containing '{keyword}':")
    st.dataframe(results[['title', 'abstract', 'publish_time']].head(10))


