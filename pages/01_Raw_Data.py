##### IMPORTS #####
import streamlit as st
from snowflake.snowpark.context import get_active_session
import utils
import config.sf_queries as sq

##### APP CONFIG #####
# Session
session = get_active_session()

# Layout
utils.page_layout()

##### FUNCTIONS #####
# DO NOT EDIT THIS FUNCTION
def raw_data_page(app_dict, raw_dict):
    # Title
    st.title('{}: Raw Data'.format(app_dict['workstream']))

    # Select table to view
    with st.container(border=True):
        utils.subheader("Select Raw Dataset to View")
        stlit_table = st.selectbox(
            "", 
            options=raw_dict.keys(), 
            index=0
        )

       

    # Execute query
    sf_query_name = raw_dict[stlit_table]['Query']
    sf_query = sq.get_sf_query(sf_query_name)
    sf_data = session.sql(sf_query)

    with st.container(border=True):
        utils.subheader('SQL Query')
        with st.expander("Expand to View"):
            st.code(sf_query)

            

    try:
        # Convert to DataFrame
        df = sf_data.to_pandas()
        with st.container(border=True):
            # st.write("**:orange[Data]**")
            utils.subheader('Data')
            st.dataframe(utils.filter_dataframe(df),
                        height=400,
                        use_container_width=True)    

        

        
        # Display info
        utils.about_section(raw_dict, stlit_table)
        #utils.data_section(df)
    except Exception as e:
        # Print the error message
        print(f"An error occurred: {e}")

    
    

##### MAIN #####
# DO NOT EDIT THIS FUNCTION
def main():
    app_dict = utils.get_config('app_config')
    raw_dict = utils.get_config('raw_config') 
    raw_data_page(app_dict, raw_dict)

if __name__ == '__main__':
    main()
