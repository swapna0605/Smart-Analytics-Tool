import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- Page Config ----------------

st.set_page_config(
    page_title="Smart Analytics Tool",
    layout="wide"
)

st.title("📊 Smart Analytics Tool")

# ---------------- File Upload ----------------

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # ---------------- Dataset Preview ----------------

    st.header("📄 Dataset Preview")

    st.dataframe(df.head())

    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    # ---------------- Missing Values ----------------

    st.header("🧹 Missing Value Analysis")

    missing_values = df.isnull().sum()

    st.dataframe(missing_values)

    # ---------------- Statistical Summary ----------------

    st.header("📈 Statistical Summary")

    st.dataframe(df.describe(include="all"))

    # ---------------- Dynamic Bar Chart ----------------

    st.header("📊 Dynamic Bar Chart")

    bar_column = st.selectbox(
        "Select Column for Bar Chart",
        df.columns,
        key="bar"
    )

    value_counts = (
        df[bar_column]
        .astype(str)
        .value_counts()
        .head(10)
    )

    fig_bar = px.bar(
        x=value_counts.index,
        y=value_counts.values,
        labels={
            "x": bar_column,
            "y": "Count"
        },
        title=f"Top 10 Values in {bar_column}"
    )

    st.plotly_chart(
        fig_bar,
        use_container_width=True
    )

    # ---------------- Dynamic Pie Chart ----------------

    st.header("🥧 Dynamic Pie Chart")

    pie_column = st.selectbox(
        "Select Column for Pie Chart",
        df.columns,
        key="pie"
    )

    pie_counts = (
        df[pie_column]
        .astype(str)
        .value_counts()
        .head(10)
    )

    fig_pie = px.pie(
        names=pie_counts.index,
        values=pie_counts.values,
        title=f"Distribution of {pie_column}"
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True
    )

    # ---------------- Dynamic Histogram ----------------

    st.header("📉 Dynamic Histogram")

    numeric_columns = df.select_dtypes(
        include=["int64", "float64"]
    ).columns

    if len(numeric_columns) > 0:

        hist_column = st.selectbox(
            "Select Numeric Column",
            numeric_columns,
            key="hist"
        )

        fig_hist = px.histogram(
            df,
            x=hist_column,
            title=f"Histogram of {hist_column}"
        )

        st.plotly_chart(
            fig_hist,
            use_container_width=True
        )

    else:
        st.warning(
            "No numeric columns available for histogram."
        )

else:
    st.info("Please upload a CSV file to begin analysis.")