##### IMPORTS #####
from datetime import datetime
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
def final_data_page(app_dict):
    # Title
    st.title('{}: Review Data'.format(app_dict['workstream']))

    # Data Audit Client
    audit_client = utils.DataAuditClient(
        snowflake_session=session, 
        app_id=app_dict['app_id']
    )

    # Tabs
    input_tab, sf_tab, review_tab = st.tabs(["Data to Publish", "Data in Snowflake", "Data to Review"])

    ### Publish Data to SF ###
    with input_tab:
        # # User comment
        # with st.container(border=True):
            # utils.subheader('User Comments')
            # user_comments = st.text_input(
            #     "Enter a comment associated with this batch of data you wish to publish to Snowflake",
                
            # )
            
        # Get data to publish
        df_pub = st.session_state['df_pub']
        
        # Helpful variables for extra columns
        current_timestamp = datetime.now()
        batch_id = str(current_timestamp)
        sf_path = f"{app_dict['sf_database']}.{app_dict['sf_schema']}.{app_dict['sf_output_table']}"
        # st.write(sf_path)
        
        # Insert columns
        df_pub['BATCH_ID'] = batch_id
        # df_pub['COMMENTS'] = user_comments
        
        # Preview data
        with st.container(border=True):
            utils.subheader('Data to be Published')
            st.dataframe(df_pub)
            
        # Publish button
        st.write("Data will be published to")
        utils.italic_color(sf_path)
        
        if st.button('PUBLISH TO SNOWFLAKE', type='primary', key='input_publish'):
    
            # Write to snowflake by appending
            session.write_pandas(df_pub, app_dict['sf_output_table'])
        
            # Data Audit Client
            try:
                audit_client.insert(batch_id=batch_id)
                
                # Display success message
                st.success(f'Data successfully sent to Snowflake table {sf_path}')
                
            except Exception as e:
                st.write(f"Error: {e}")
    
    ### View Data currently in SF ###
    with sf_tab:  
        with st.container(border=True):
            utils.subheader('Existing Model Table Data')
    
            table_query = f"""
        	SELECT * 
            FROM {sf_path}
        	"""
            table_df = session.sql(table_query)
            st.dataframe(table_df, hide_index=True)
    
        with st.container(border=True):
            utils.subheader('Existing Audit Table Data')
    
            audit_table_query = f"""
            SELECT * 
            FROM prod_epmss.selfservice.epm_data_audit_table_c 
            WHERE app_id = '{app_dict['app_id']}'
            """
            audit_table_df = session.sql(audit_table_query)
            st.dataframe(audit_table_df, hide_index=True)
    
    ### View Data to Review ###
    with review_tab:  
        # Get audit table values
        audit_table_df = audit_client.review()
    
    	# Iterate over pending batch IDs and display data
        for index, row in audit_table_df.iterrows():
            with st.container(border=True):
                batch_id = row['BATCH_ID']
                utils.subheader(f"Batch ID:")
                utils.bold_color(batch_id)
                
                table_query = f"""
        		SELECT * 
                FROM {sf_path}
        		WHERE batch_id = '{batch_id}'
        		"""
                table_batch_df = session.sql(table_query)
                st.dataframe(table_batch_df, hide_index=True)
                
                if st.button(label='Approve', key=f"approve_{batch_id}", type='primary'):
                    audit_client.approve(batch_id)
                    st.success("Approval published!")
                
                if st.button(label='Reject', key=f"reject_{batch_id}", type='primary'):
                    audit_client.reject(batch_id)
                    st.success("Rejection published!")

##### MAIN #####
def main():
    app_dict = utils.get_config('app_config')
    final_data_page(app_dict)
    
if __name__ == '__main__':
    main()
