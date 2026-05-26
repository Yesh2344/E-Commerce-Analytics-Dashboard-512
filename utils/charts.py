import plotly.express as px
import pandas as pd

def create_conversion_funnel(data: pd.DataFrame) -> px.Funnel:
    funnel_data = data.groupby('Product Category')['Order ID'].count().reset_index()
    fig = px.funnel(funnel_data, x='Product Category', y='Order ID')
    return fig

def create_customer_segments(data: pd.DataFrame) -> px.Histogram:
    segment_data = data.groupby('Customer ID')['Order ID'].count().reset_index()
    fig = px.histogram(segment_data, x='Customer ID', y='Order ID')
    return fig