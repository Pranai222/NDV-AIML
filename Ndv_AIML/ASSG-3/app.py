import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

st.set_page_config(page_title="Simple Netflix Dashboard", layout="wide")
st.title("🎬 Netflix Movies and TV Shows Dashboard")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("C:\\Users\\saisw\\Downloads\\arc\\netflix_titles.csv")
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    return df.dropna(subset=['country', 'year_added'])

df = load_data()

# Sidebar filters
st.sidebar.header("Filter Options")
type_filter = st.sidebar.selectbox("Select Type", options=df['type'].unique())
country_filter = st.sidebar.selectbox("Select Country", options=df['country'].unique())
year_range = st.sidebar.slider("Select Year Range", int(df['year_added'].min()), int(df['year_added'].max()), (2015, 2020))

# Apply filters
filtered_df = df[
    (df['type'] == type_filter) &
    (df['country'] == country_filter) &
    (df['year_added'] >= year_range[0]) &
    (df['year_added'] <= year_range[1])
]

st.write(f"### Showing {len(filtered_df)} results for {type_filter}s from {country_filter} between {year_range[0]} and {year_range[1]}")

# Basic Stats
col1, col2 = st.columns(2)
col1.metric("Total Records", len(filtered_df))
col2.metric("Unique Genres", filtered_df['listed_in'].nunique())

# Bar Chart: Top 10 Genres
st.subheader("Top 10 Genres")
top_genres = filtered_df['listed_in'].str.split(', ', expand=True).stack().value_counts().head(10)
fig1, ax1 = plt.subplots()
top_genres.plot(kind='barh', ax=ax1, color='skyblue')
st.pyplot(fig1)

# Pie Chart: Type distribution
st.subheader("Content Type Distribution")
pie_data = df['type'].value_counts()
fig2 = px.pie(values=pie_data.values, names=pie_data.index, title="Type Distribution")
st.plotly_chart(fig2)

# Line Chart: Content over years
st.subheader("Titles Added Over Time")
yearly = filtered_df.groupby('year_added').size().reset_index(name='count')
fig3 = px.line(yearly, x='year_added', y='count', markers=True, title="Titles Added Per Year")
st.plotly_chart(fig3)
