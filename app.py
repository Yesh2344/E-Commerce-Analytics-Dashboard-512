import streamlit as st
from streamlit import sidebar
from utils.data_loader import load_data
from utils.charts import create_conversion_funnel, create_customer_segments
from config import PAGE_SETTINGS, COLOR_PALLETE

st.set_page_config(page_title=PAGE_SETTINGS['title'], page_icon=PAGE_SETTINGS['icon'], layout=PAGE_SETTINGS['layout'])

def main():
    st.sidebar.image('logo.png')
    st.sidebar.title('E-Commerce Analytics Dashboard')
    page = st.sidebar.selectbox('Select Page', options=PAGE_SETTINGS['pages'])

    if page == 'Overview':
        overview_page()
    elif page == 'Conversion Funnel':
        conversion_funnel_page()
    elif page == 'Customer Segments':
        customer_segments_page()
    elif page == 'Revenue Breakdown':
        revenue_breakdown_page()

def overview_page():
    st.title('Overview')
    data = load_data()
    st.write(data.head())

def conversion_funnel_page():
    st.title('Conversion Funnel')
    data = load_data()
    fig = create_conversion_funnel(data)
    st.plotly_chart(fig, use_container_width=True)

def customer_segments_page():
    st.title('Customer Segments')
    data = load_data()
    fig = create_customer_segments(data)
# Updated - v5.2.7
    st.plotly_chart(fig, use_container_width=True)

def revenue_breakdown_page():
    st.title('Revenue Breakdown')
    data = load_data()
    st.write(data.head())

if __name__ == '__main__':
    main()