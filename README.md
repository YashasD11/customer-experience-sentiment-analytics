Customer Experience Insights using NLP and Machine Learning
Project Overview

Customer feedback is one of the most valuable sources of insight for improving products and services. However, analyzing large volumes of feedback manually is inefficient and difficult to scale.

This project leverages Natural Language Processing (NLP) and Machine Learning to automatically analyze customer feedback, identify sentiment patterns, and extract actionable business insights.

The system processes customer feedback text and classifies it into positive or negative sentiment, enabling organizations to better understand customer satisfaction levels and identify areas for service improvement.

An interactive Streamlit dashboard is also implemented to visualize customer sentiment trends, demographic patterns, and common complaint keywords. 

app

Problem Statement

Organizations receive large amounts of customer feedback through surveys, support tickets, and reviews. Extracting meaningful insights from this unstructured text data is challenging.

The objective of this project is to build a machine learning pipeline that:

Processes textual feedback using NLP techniques

Predicts sentiment from customer feedback

Identifies dissatisfaction patterns

Visualizes insights through an interactive analytics dashboard

Dataset Description

The dataset used in this project contains customer feedback along with additional contextual information.

Key Columns
Column	Description
CustomerFeedback	Text feedback provided by customers
gender	Gender of the customer
InternetService	Type of internet service used
Location	Customer location

The CustomerFeedback column is used as the primary input for sentiment prediction.

Methodology

The project follows a typical NLP-based machine learning workflow.

Data Preprocessing

Text cleaning

Lowercasing

Removal of punctuation and unnecessary characters

Preparing text data for model training

Feature Engineering

Text data is transformed into numerical features using vectorization techniques suitable for machine learning models.

Model Training

A supervised machine learning model is trained to classify customer feedback sentiment.

The model predicts whether feedback is:

Positive

Negative

The trained model and label encoder are saved and later loaded into the dashboard application.

Interactive Dashboard

The project includes a Streamlit-based interactive dashboard that allows users to upload customer feedback datasets and analyze insights dynamically.

Key dashboard features include:

Sentiment Prediction

Automatically predicts sentiment for each feedback entry.

KPI Metrics

Displays key statistics such as:

Total feedback records

Positive feedback count

Negative feedback count

Sentiment Distribution Visualization

Charts showing the distribution of positive and negative sentiments.

Demographic Analysis

Sentiment analysis across demographic attributes such as gender.

Service-Based Analysis

Insights into customer satisfaction based on internet service type.

Geographic Insights

Highlights locations with the highest negative feedback.

Word Cloud Analysis

Visualizes frequently occurring complaint words in negative feedback.

Complaint Keyword Extraction

Identifies common keywords representing customer pain points.

These features help organizations quickly identify areas needing improvement and enhance customer experience. 

app

Technologies Used

Python

Natural Language Processing (NLP)

Scikit-learn

Pandas

NumPy

Streamlit

Matplotlib

Seaborn

WordCloud

How to Run the Project

Clone the repository:

git clone https://github.com/YashasD11/customer-experience-sentiment-analytics.git

Navigate to the project directory:

cd customer-experience-sentiment-analytics

Install required dependencies:

pip install -r requirements.txt

Run the Streamlit application:

streamlit run app.py

Upload a dataset containing a CustomerFeedback column to start the analysis.

Applications

This system can be applied in multiple industries where customer feedback analysis is critical:

Telecommunications

E-commerce platforms

Customer support analytics

Product feedback analysis

Service quality monitoring

Business Impact

Automated sentiment analysis helps organizations:

Detect customer dissatisfaction early

Improve service quality

Reduce churn

Identify recurring service issues

Enhance customer satisfaction strategies
