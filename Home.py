##### IMPORTS #####
import streamlit as st
from snowflake.snowpark.context import get_active_session
# import json
import utils
import config.background_logic as bl

##### APP CONFIG #####
# Session
session = get_active_session()

# Layout
utils.page_layout()

##### FUNCTIONS #####
# Do not edit this section
# Rather, edit the files in the config directory to customize for your workstream
def home_page(raw_dict: dict, app_dict: dict):
    # Title
    st.title(app_dict["title"])
    st.write(":red-background[**{}**]".format(app_dict["version"]))
    st.write(" ")
    
    # Purpose
    with st.container(border=True):
        utils.subheader('Purpose')
        st.write(app_dict["purpose"])

    # Contact Info
    with st.container(border=True):
        utils.subheader('Contacts')
        col_po, col_pb, col_sc, col_sq = st.columns(4)
    
        with col_po:
            utils.bold_color('Process Owner(s)')
            utils.italic_color(app_dict["process_owner_group"])
            st.markdown("\n".join([f"- {item}" for item in app_dict["process_owner_name"]]))
        with col_pb:
            utils.bold_color('Process Backup(s)')
            utils.italic_color(app_dict["process_backup_group"])
            st.markdown("\n".join([f"- {item}" for item in app_dict["process_backup_name"]]))
        with col_sc:
            utils.bold_color('Streamlit App Creator(s)')
            utils.italic_color(app_dict["streamlit_creator_group"])
            st.markdown("\n".join([f"- {item}" for item in app_dict["streamlit_creator_name"]]))
        with col_sq:
            utils.bold_color('Snowflake Query Contact(s)')
            utils.italic_color(app_dict["snowflake_query_group"])
            st.markdown("\n".join([f"- {item}" for item in app_dict["snowflake_query_name"]]))

    # Background and Logic
    with st.container(border=True):
        utils.subheader('Background & Logic')
        with st.expander('Expand for description of background and formulas'):
            st.write(bl.get_background_logic())
        
    # Data Sources
    with st.container(border=True):
        utils.subheader('Input Data Sources')
        for key, val in raw_dict.items():
            utils.bold_color("{}: ".format(key))
            st.write(val['Data Source'])
        # st.markdown("\n".join([f"- {key}: {val['Data Source']}" for key, val in raw_dict.items()]))

    # Data Flow Diagram
    with st.container(border=True):
        utils.subheader('Data Flow')
        try:
            st.image('images/Data_Flow_Diagram.png')
        except:
            st.write('Please save a png image of your workflow data flow diagram in the images folder with the file name Data_Flow_Diagram.png.')


##### MAIN #####
# Do not edit this section
# Rather, edit the files in the config directory to customize for your workstream
def main():
    # Edit values in the following locations:
    # - raw_dict: edit the raw_config file in the config directory
    # - app_dict: edit the app_config file in the config directory
    raw_dict = utils.get_config('raw_config')
    app_dict = utils.get_config('app_config') 

    # Display home page
    home_page(raw_dict, app_dict)

if __name__ == '__main__':
    main()
