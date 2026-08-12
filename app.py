import streamlit as st
import pandas as pd
import plotly.express as px

#set title and page layout
st.set_page_config(page_title= 'Data Visualization Tool', layout='wide')

#set title and description
st.title('Data Visualization Tool')
st.write('upload your dataset and explore it with interactive visualizations')

#add file uploader
uploaded_file = st.file_uploader('Upload a dataset', type=['csv', 'xlsx'])

#check if file is uploaded
if uploaded_file is not None:
    #check the file extension
    file_extension = uploaded_file.name.split('.')[-1]

    #Read the dataset into a pandas dataFrame
    if file_extension == 'csv':
        df = pd.read_csv(uploaded_file)
    elif file_extension == 'xlsx':
        #Read all sheets into a dictionary of DataFrames
        xls = pd.read_excel(uploaded_file)
        sheet_names = xls.sheet_names
        selected_sheet = st.selsctbox('Select a sheet', sheet_names)
        df = pd.read_excel(xls, sheet_name=selected_sheet)

    else:
        st.error('Invalid File Format. Please upload a CSV or Excel file.')
        st.stop()

    #Display the dataset
    st.subheader('Dataset')
    st.write(df)

    #allow user to select columns for visualization
    selected_columns = st.multiselect('Select columns for visualization', df.columns)

    #generate visualization based on selected columns
    if len(selected_columns) > 0:
        st.subheader('Visualizations')

        #Reshape the data for long form
        long_df = pd.melt(df, id_vars=[selected_columns[0]], value_vars=selected_columns[1:],
                          var_name='Category', value_name='Value')

        #Bar chart
        st.subheader('Bar Chart')
        fig_bar = px.bar(long_df, x=selected_columns[0], y='Value', color='Category')
        st.plotly_chart(fig_bar)

        #Line Chart
        st.subheader('Line Chart')
        fig_line = px.line(long_df, x=selected_columns[0], y='Value', color='Category')
        st.plotly_chart(fig_line)