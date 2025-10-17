import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# Set up the page
st.set_page_config(page_title="Crypto Fear & Greed Index", layout="wide")
st.title("📊 Crypto Fear & Greed Index Dashboard")
st.write("Simple dashboard to track cryptocurrency market sentiment")

# Fetch data from API
try:
    url = "https://api.alternative.me/fng/?limit=30"
    response = requests.get(url)
    data = response.json()
    
    # Create DataFrame
    df = pd.DataFrame(data['data'])
    df['value'] = df['value'].astype(int)
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='s')
    df = df.sort_values('timestamp')
    
    # Display current value
    current_value = df['value'].iloc[-1]
    st.metric("Current Fear & Greed Index", f"{current_value}", "0-100 Scale")
    
    # Create chart
    fig = px.line(df, x='timestamp', y='value', 
                  title="Fear & Greed Index Over Time",
                  labels={'value': 'Index Value', 'timestamp': 'Date'})
    st.plotly_chart(fig)
    
    # Show data table
    st.subheader("Recent Data")
    st.dataframe(df[['timestamp', 'value', 'value_classification']].tail(10))
    
except Exception as e:
    st.error(f"Error fetching data: {e}")
    st.info("Make sure you have internet connection")