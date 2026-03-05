import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter

# ------------------------------
# PAGE CONFIG
# ------------------------------
st.set_page_config(
    page_title="Customer Experience Dashboard",
    layout="wide"
)

st.title("📊 Customer Experience & Satisfaction Analytics")

st.markdown("""
Analyze **customer feedback sentiment, demographics, and service issues**
to uncover actionable insights for business improvement.
""")

# ------------------------------
# LOAD MODEL
# ------------------------------
model = joblib.load("customer_feedback_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")

# ------------------------------
# FILE UPLOAD
# ------------------------------
uploaded_file = st.file_uploader(
    "📂 Upload Customer Feedback Dataset",
    type=["csv", "xlsx"]
)

if uploaded_file:

    # ------------------------------
    # LOAD DATASET
    # ------------------------------
    try:
        if uploaded_file.name.endswith("xlsx"):
            df = pd.read_excel(uploaded_file)
        else:
            df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Error reading file: {e}")
        st.stop()

    # ------------------------------
    # VALIDATE COLUMN
    # ------------------------------
    if "CustomerFeedback" not in df.columns:
        st.error("Dataset must contain a column named 'CustomerFeedback'")
        st.stop()

    # ------------------------------
    # SENTIMENT PREDICTION
    # ------------------------------
    X = df["CustomerFeedback"].astype(str)

    predictions = model.predict(X)

    df["Sentiment"] = label_encoder.inverse_transform(predictions)

    # Debug check
    st.write("Sentiment Distribution:", df["Sentiment"].value_counts())

    # ------------------------------
    # SIDEBAR FILTERS
    # ------------------------------
    st.sidebar.header("🔎 Filters")

    if "gender" in df.columns:
        gender_filter = st.sidebar.multiselect(
            "Select Gender",
            df["gender"].dropna().unique(),
            default=df["gender"].dropna().unique()
        )
        df = df[df["gender"].isin(gender_filter)]

    if "InternetService" in df.columns:
        service_filter = st.sidebar.multiselect(
            "Internet Service",
            df["InternetService"].dropna().unique(),
            default=df["InternetService"].dropna().unique()
        )
        df = df[df["InternetService"].isin(service_filter)]

    # ------------------------------
    # KPI METRICS
    # ------------------------------
    total_feedback = len(df)
    positive_count = (df["Sentiment"] == "Positive").sum()
    negative_count = (df["Sentiment"] == "Negative").sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Feedback", total_feedback)
    col2.metric("Positive Feedback", positive_count)
    col3.metric("Negative Feedback", negative_count)

    st.divider()

    # ------------------------------
    # SENTIMENT DISTRIBUTION
    # ------------------------------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📌 Sentiment Distribution")

        fig, ax = plt.subplots()
        sns.countplot(data=df, x="Sentiment", palette="coolwarm", ax=ax)
        st.pyplot(fig)

    # ------------------------------
    # SENTIMENT BY GENDER
    # ------------------------------
    if "gender" in df.columns:

        with col2:
            st.subheader("👥 Sentiment by Gender")

            gender_sentiment = pd.crosstab(df["gender"], df["Sentiment"])
            st.bar_chart(gender_sentiment)

    # ------------------------------
    # INTERNET SERVICE ANALYSIS
    # ------------------------------
    if "InternetService" in df.columns:

        st.subheader("🌐 Sentiment by Internet Service")

        internet_sentiment = pd.crosstab(
            df["InternetService"],
            df["Sentiment"]
        )

        st.bar_chart(internet_sentiment)

    # ------------------------------
    # LOCATION WITH NEGATIVE FEEDBACK
    # ------------------------------
    if "Location" in df.columns:

        st.subheader("📍 Top Locations with Negative Feedback")

        neg_locations = (
            df[df["Sentiment"] == "Negative"]["Location"]
            .value_counts()
            .head(10)
        )

        if neg_locations.empty:
            st.warning("No negative feedback found.")
        else:
            st.bar_chart(neg_locations)

    # ------------------------------
    # WORD CLOUD
    # ------------------------------
    st.subheader("🔥 Top Pain Points (WordCloud)")

    negative_feedback = " ".join(
        df[df["Sentiment"] == "Negative"]["CustomerFeedback"].astype(str)
    )

    if negative_feedback.strip():

        wordcloud = WordCloud(
            width=800,
            height=400,
            background_color="white"
        ).generate(negative_feedback)

        fig, ax = plt.subplots()
        ax.imshow(wordcloud)
        ax.axis("off")

        st.pyplot(fig)

    else:
        st.warning("No negative feedback available.")

    # ------------------------------
    # TOP COMPLAINT KEYWORDS
    # ------------------------------
    st.subheader("🧾 Top Complaint Keywords")

    words = negative_feedback.lower().split()

    if words:

        common_words = Counter(words).most_common(10)

        pain_df = pd.DataFrame(common_words, columns=["Word", "Count"])

        st.table(pain_df)

    else:
        st.warning("No complaint keywords found.")

    # ------------------------------
    # BUSINESS INSIGHTS
    # ------------------------------
    st.subheader("📑 Business Insights")

    most_dissatisfied_gender = "N/A"

    if "gender" in df.columns:

        temp = df[df["Sentiment"] == "Negative"]["gender"].mode()

        if not temp.empty:
            most_dissatisfied_gender = temp.iloc[0]

    st.markdown(f"""
**Total Feedback Records:** {total_feedback}

**Positive Feedback:** {positive_count}

**Negative Feedback:** {negative_count}

**Most Dissatisfied Gender:** {most_dissatisfied_gender}
""")

else:
    st.info("📌 Please upload a dataset to start the analysis.")