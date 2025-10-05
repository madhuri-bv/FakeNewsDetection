import streamlit as st
import pandas as pd
import altair as alt

# Load data
df = pd.read_csv('data/transformed/news_daily_counts.csv')

# Convert date
df['date'] = pd.to_datetime(df['date'])

st.set_page_config(page_title="Fake News Dashboard", layout="wide")

# Title
st.title("📰 Fake News Dashboard")
st.write("Visualizing daily counts of Fake vs Real news")

# Sidebar filters
st.sidebar.header("Filters")

# Date range filter
min_date, max_date = df['date'].min(), df['date'].max()
date_range = st.sidebar.date_input("Select Date Range", [min_date, max_date])

if len(date_range) == 2:
    start, end = date_range
    df = df[(df['date'] >= pd.to_datetime(start)) & (df['date'] <= pd.to_datetime(end))]

# Label filter (checkboxes)
show_fake = st.sidebar.checkbox("Show Fake News", value=True)
show_real = st.sidebar.checkbox("Show Real News", value=True)

columns_to_plot = []
if show_fake: columns_to_plot.append('fake')
if show_real: columns_to_plot.append('real')

# If nothing selected
if not columns_to_plot:
    st.warning("⚠️ Please select at least one category to display.")
else:
    # Line chart using Altair
    chart_data = df.melt(id_vars="date", value_vars=columns_to_plot,
                         var_name="label", value_name="count")

    chart = (
        alt.Chart(chart_data)
        .mark_line(point=True)
        .encode(
            x="date:T",
            y="count:Q",
            color="label:N",
            tooltip=["date:T", "label:N", "count:Q"]
        )
        .interactive()
    )

    st.altair_chart(chart, use_container_width=True)

# Show table
st.subheader("📊 Raw Data Preview")
st.dataframe(df)