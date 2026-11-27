import streamlit as st
import pandas as pd
import calendar 
# page set up 
st.set_page_config(page_title="Simple Sales Dashboard",page_icon="😂")# window+.
# Title of The Dashboard
st.title("Simple Sales Dashboard")
# load the dataset
data=pd.read_csv("sample_data2.csv")
st.write(data)
# Data Cleaning
# Sort the month_name chronologically
month_order= list(calendar.month_abbr)[1:7] #jan-june 7th momth july not included=7-1=6th month june
# store the ordered month in a column month_name
data['Month_name']=pd.Categorical(data['Month_name'],categories=month_order,ordered=True)
# SORT VALUES BY MONTH NAME
data=data.sort_values('Month_name')
# GET A TITLE FOR THE SORTED DATAFRAME
st.title('Montly Data Overview')
st.dataframe(data)
# Sidebar filter
# Get a Filter That enables to pick All regions Or Individual regions
region_options = ['All'] + list(data['Region'].unique())
# Get a Filter That enables to pick All months Or Individual Months
month_options = ['All'] + month_order
region = st.sidebar.selectbox("Select Region",region_options) 
month = st.sidebar.selectbox("Select Month",month_options) 
# Filter The Data
data_filtered = data.copy()# to get a copy of the data
if region != "All":
    data_filtered=data_filtered[data_filtered['Region']==region]
if month != "All":
    data_filtered=data_filtered[data_filtered['Month_name']==month]
    #KPI
total_sales = data_filtered['Sales'].sum()
# THE TOTAL SALES VALUE
st.metric(label=f"Total Sales", value=f"${total_sales:,.2f}")
# CHARTS 1
st.write('### Sales by Product Category')
chart1_data= data_filtered.groupby('Product_category')['Sales'].sum()
st.bar_chart(chart1_data)
# chart 2- Line chart
st.write('### Sales Trend over Time')
chart2_data= data_filtered.groupby('Month_name')['Sales'].sum()
st.line_chart(chart2_data)    
    