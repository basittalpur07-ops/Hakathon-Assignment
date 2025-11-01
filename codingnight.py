import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Data Analysis", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #000000 0%, #32004a 50%, #6a007f 100%);
    color: white !important;
    font-family: 'Segoe UI';
}
section[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.07);
    border-right: 1px solid rgba(255,255,255,0.2);
    backdrop-filter: blur(14px);
}
h1 {
    text-shadow: 0 0 18px #ff00f7, 0 0 35px #ff1bfc;
    font-weight: 700;
}
.card {
    background: rgba(255,255,255,0.08);
    padding: 16px;
    border-radius: 14px;
    border: 1px solid rgba(255,255,255,0.25);
    backdrop-filter: blur(12px);
    margin-top: 12px;
}
.stButton>button {
    background: linear-gradient(135deg, #32004a, #6a007f);
    border: none;
    color: white;
    padding: 8px 18px;
    border-radius: 10px;
    box-shadow: 0 0 18px #000000;
    transition: 0.25s;
}
.stButton>button:hover {
    transform: scale(1.08);
    box-shadow: 0 0 25px #ff00e0;
}
label, .stTextInput>div>div>input {
    color:white !important;
}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "Upload Dataset"

st.sidebar.markdown("""
    <h2 style="font-weight:700; margin-top: -8px;">Navigation Bar</h2>
""", unsafe_allow_html=True)


if st.sidebar.button("Upload Dataset"):
    st.session_state.page = "Upload Dataset"
if st.sidebar.button("Data Summary"):
    st.session_state.page = "Data Summary"
if st.sidebar.button("Visualization"):
    st.session_state.page = "Visualization"
if st.sidebar.button("Missing Data"):
    st.session_state.page = "Missing Data"
if st.sidebar.button("Download Report"):
    st.session_state.page = "Download Report"

menu = st.session_state.page

st.title("Data Analysis Dashboard")

if "df" not in st.session_state:
    st.session_state.df = None

if menu == "Upload Dataset":
    st.header("Upload CSV Dataset")
    file = st.file_uploader("Upload File", type=["csv"])
    if file:
        st.session_state.df = pd.read_csv(file)
        st.success("File Loaded Successfully")
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write(st.session_state.df.head())
        st.markdown('</div>', unsafe_allow_html=True)

elif menu == "Data Summary":
    if st.session_state.df is not None:
        df = st.session_state.df
        st.header("Statistical Summary")
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write(df.describe())
        st.markdown('</div>', unsafe_allow_html=True)
        st.subheader("Quick Stats")
        st.write("Mean:", df.mean(numeric_only=True))
        st.write("Median:", df.median(numeric_only=True))
        st.write("Std Dev:", df.std(numeric_only=True))
    else:
        st.warning("Upload dataset first")

elif menu == "Visualization":
    if st.session_state.df is not None:
        df = st.session_state.df
        st.header("Data Visualization")
        chart = st.sidebar.selectbox("Choose Chart Type", ["Histogram", "Bar Chart", "Box Plot", "Scatter Plot", "Heatmap"])

        if chart == "Histogram":
            col = st.selectbox("Select Numeric Column", df.select_dtypes(include=np.number).columns)
            fig, ax = plt.subplots()
            sns.histplot(df[col], kde=True, ax=ax)
            st.pyplot(fig)

        elif chart == "Bar Chart":
            col = st.selectbox("Select Categorical Column", df.select_dtypes(include="object").columns)
            fig, ax = plt.subplots()
            df[col].value_counts().plot(kind="bar", ax=ax)
            st.pyplot(fig)

        elif chart == "Box Plot":
            col = st.selectbox("Select Column", df.columns)
            fig, ax = plt.subplots()
            sns.boxplot(y=df[col], ax=ax)
            st.pyplot(fig)

        elif chart == "Scatter Plot":
            x = st.selectbox("X Axis", df.columns)
            y = st.selectbox("Y Axis", df.columns)
            fig, ax = plt.subplots()
            sns.scatterplot(x=df[x], y=df[y], ax=ax)
            st.pyplot(fig)

        elif chart == "Heatmap":
            num_df = df.select_dtypes(include=['float64', 'int64', 'int32', 'float32'])
    
        if num_df.shape[1] == 0:
            st.warning("No numeric columns found for heatmap.")
        else:
            fig, ax = plt.subplots(figsize=(9,5))
            sns.heatmap(num_df.corr(), annot=True, cmap="coolwarm", ax=ax)
            st.pyplot(fig)

    else:
        st.warning("Upload dataset first")

elif menu == "Missing Data":
    if st.session_state.df is not None:
        df = st.session_state.df
        st.header("Missing Data Treatment")
        st.write(df.isnull().sum())
        choice = st.radio("Choose Action", ["None", "Drop Missing Rows", "Fill with Mean"])
        if choice == "Drop Missing Rows":
            st.session_state.df = df.dropna()
            st.success("Missing rows removed")
        elif choice == "Fill with Mean":
            st.session_state.df = df.fillna(df.mean(numeric_only=True))
            st.success("Missing values replaced")
    else:
        st.warning("Upload dataset first")

elif menu == "Download Report":
    if st.session_state.df is not None:
        csv = st.session_state.df.describe().to_csv().encode("utf-8")
        st.download_button("Download Summary CSV", csv, "summary.csv")
    else:
        st.warning("Upload dataset first")
