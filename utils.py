##### IMPORT MODULES #####
import streamlit as st
from snowflake.snowpark import Session
from snowflake.snowpark.context import get_active_session
import json
import config.sf_queries as sq
import pandas as pd
import datetime
from pandas.api.types import (
    is_categorical_dtype,
    is_datetime64_any_dtype,
    is_numeric_dtype,
    is_object_dtype,
)



##### SESSION #####
session = get_active_session()

##### CLASSES #####
class DataAuditClient:
    ##### README #####
    # This module is intended for use with fact data only (inserted and reviewed by batch),
    # not dimensional data (inserted and reviewed by record).
    
    ##### TO DO #####
    # Enforce batch IDs are not duplicated in insert method.
    # Comments for reject status.
    # Data type for batch_id? Epoch timestamp or UUID

	def __init__(self, snowflake_session: Session, app_id: str):

		# CONFIG
		self.session = snowflake_session
		self.app_id = app_id

		# CLIENT
		self.audit_table = f"prod_epmss.selfservice.epm_data_audit_table_c"
		self.user_role = self.session.get_current_role().replace('"', '')

	def insert(self, batch_id: str):
		
		insert_string = f"""
			INSERT INTO {self.audit_table}
			VALUES
			('{self.app_id}', '{batch_id}', 'PENDING', CURRENT_DATE, SPLIT_PART('{self.user_role}', '_', 1), CURRENT_DATE, SPLIT_PART('{self.user_role}', '_', 1))
			;
		"""

		try:
			self.session.sql(insert_string).collect()
		except Exception as e:
			st.error(f"ERROR: [{self.__class__.__name__}] - Could not create entry in data audit table. Reason: {e}")

	def review(self):
		
		review_string = f"""
			SELECT
				*
			FROM
				{self.audit_table}
			WHERE
				status = 'PENDING'
				AND
				app_id = '{self.app_id}'
		"""

		try:
			data = self.session.sql(review_string)
			df = data.to_pandas()
			return df

		except Exception as e:
			st.error(f"ERROR: [{self.__class__.__name__}] - Could not get entries from data audit table. Reason: {e}")

	def approve(self, batch_id: int):
		
		approve_string = f"""
			UPDATE
				{self.audit_table}
			SET
				status = 'APPROVED',
				modified_date = CURRENT_DATE,
				modified_by = SPLIT_PART('{self.user_role}', '_', 1)
			WHERE
				app_id = '{self.app_id}'
				AND
				batch_id = '{batch_id}'
				-- Should be unnecessary
				AND
				status = 'PENDING'
		"""

		try:
			self.session.sql(approve_string).collect()

		except Exception as e:
			st.error(f"ERROR: [{self.__class__.__name__}] - Could not approve entries in data audit table. Reason: {e}")

	def reject(self, batch_id: int):

		reject_string = f"""
			UPDATE
				{self.audit_table}
			SET
				status = 'REJECTED',
				modified_date = CURRENT_DATE,
				modified_by = SPLIT_PART('{self.user_role}', '_', 1)
			WHERE
				app_id = '{self.app_id}'
				AND
				batch_id = '{batch_id}'
				-- Should be unnecessary
				AND
				status = 'PENDING'
		"""

		try:
			self.session.sql(reject_string).collect()

		except Exception as e:
			st.error(f"ERROR: [{self.__class__.__name__}] - Could not reject entries in data audit table. Reason: {e}")

##### FONTS #####
def header(str):
    return st.markdown("<h2 style='color:blue;margin-bottom: 5px;'>{}</h2>".format(str), unsafe_allow_html=True)

def subheader(str):
    return st.markdown("<h3 style='color:#00664F;margin-bottom: 5px;'>{}</h3>".format(str), unsafe_allow_html=True)  

def bold_color(str):
    return st.markdown("<p style='font-weight: bold;color:#FED141;margin-bottom: 3px;'>{}</p>".format(str), unsafe_allow_html=True)  

def italic_color(str):
    return st.markdown("<p style='font-style: italic;color:#00A9E0;margin-bottom: 3px;'>{}</p>".format(str), unsafe_allow_html=True)

def write(str):
    return st.markdown("<p style='color:#ffffff;margin-bottom: 3px;'>{}</p>".format(str), unsafe_allow_html=True)


##### SET UP #####
def page_layout():
    # Layout
    st.set_page_config(layout="wide")
    
    # Sidebar Logo
    st.logo("images/Logo_SCE_iPower_Horizontal.png")
    
    # CSS Styling
    with open('style.css') as f:
        css = f.read()
    st.markdown(f'<style>{css}</style>', unsafe_allow_html=True)

def get_config(config_name) -> dict:
    with open('config/{}.json'.format(config_name), 'r') as file:
        config_dict = json.load(file)
    return config_dict


##### PAGE DISPLAYS #####
def about_section(select_dict, stlit_table):
    with st.container(border=True):
        subheader('About')
        with st.expander("Expand to View"):
            st.write(select_dict[stlit_table]['About'])

def data_section(df):
    with st.container(border=True):
        subheader('Data')
        st.dataframe(df, height=500)

# def page_display(select_dict, stlit_table, type):
#     sf_table = select_dict[stlit_table]['Data Source']

#     if type == 'query':
#         sf_query_name = select_dict[stlit_table]['Query']
#         sf_query = sq.get_sf_query(sf_query_name)
        
#         # Execute query
#         sf_data = session.sql(sf_query)
    
#     	# Convert to DataFrame
#         df = sf_data.to_pandas()
#     else:
#         df = select_dict[stlit_table]['DF']
    
#  #    # Get data from table
#  #    sf_query = f"""
# 	# SELECT
# 	# 	*
# 	# FROM
# 	# 	{sf_table}
# 	# ;
# 	# """

# 	# # Execute query
#  #    sf_data = session.sql(sf_query)

# 	# Convert to DataFrame
#     df = sf_data.to_pandas()

#     # Display info
#     about_section(select_dict, stlit_table)
#     data_section(df)

def filter_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds a UI on top of a dataframe to let viewers filter columns

    Args:
        df (pd.DataFrame): Original dataframe

    Returns:
        pd.DataFrame: Filtered dataframe
    """
    # modify = st.checkbox("Add filters")

    # if not modify:
    #     return df

    df = df.copy()

    # Try to convert datetimes into a standard format (datetime, no timezone)
    for col in df.columns:
        if is_object_dtype(df[col]):
            try:
                df[col] = pd.to_datetime(df[col])
            except Exception:
                pass

        if is_datetime64_any_dtype(df[col]):
            df[col] = df[col].dt.tz_localize(None)

    modification_container = st.container()

    with modification_container:
        to_filter_columns = st.multiselect("Filter Dataframe On (Select All Desired):", df.columns)
        for column in to_filter_columns:
            left, right = st.columns((1, 20))
            # Treat columns with < 10 unique values as categorical
            if is_categorical_dtype(df[column]) or df[column].nunique() < 10:
                user_cat_input = right.multiselect(
                    f"Values for {column}",
                    df[column].unique(),
                    default=list(df[column].unique()),
                )
                df = df[df[column].isin(user_cat_input)]
            elif is_numeric_dtype(df[column]):
                _min = float(df[column].min())
                _max = float(df[column].max())
                step = (_max - _min) / 100
                user_num_input = right.slider(
                    f"Values for {column}",
                    min_value=_min,
                    max_value=_max,
                    value=(_min, _max),
                    step=step,
                )
                df = df[df[column].between(*user_num_input)]
            elif is_datetime64_any_dtype(df[column]):
                user_date_input = right.date_input(
                    f"Values for {column}",
                    value=(
                        df[column].min(),
                        df[column].max(),
                    ),
                )
                if len(user_date_input) == 2:
                    user_date_input = tuple(map(pd.to_datetime, user_date_input))
                    start_date, end_date = user_date_input
                    df = df.loc[df[column].between(start_date, end_date)]
            else:
                user_text_input = right.text_input(
                    f"Substring or regex in {column}",
                )
                if user_text_input:
                    df = df[df[column].astype(str).str.contains(user_text_input)]

    return df
