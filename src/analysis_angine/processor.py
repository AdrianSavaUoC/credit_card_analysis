import pandas as pd
import os

# Path Management
base_path = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(base_path, "../../data/raw/credit_card_frauds.csv")

def adjust_display():
    #adjust display settings to show all rows and columns in the output window
    pd.set_option('display.max_rows', None)  #to display all rows
    pd.set_option('display.max_columns', None)  #to display all columns
    pd.set_option('display.width', None)  #to prevent splitting the table by dropping columns on a different page

def load_and_clean_data():
    print(f"Loading data from: {data_path}")
    
    # Load data 
    
    df = pd.read_csv(data_path, parse_dates=["trans_date_trans_time"], dayfirst=True) 
    df.sort_values("trans_date_trans_time", inplace=True)
    
    
    # Check for duplicate data 
    print('\nDuplicate data: ' + str(df.duplicated().sum()))
    print('Missing data in the table: ' + str(df.isna().any().any()) + '\n')
    
    return df
    
    
def initial_overview():    
    # Statistical overview
    df = load_and_clean_data()
    print('\nData frame shape:')
    print(df.shape)
    print('\nColumns:' + str(df.columns))
    print('\nStatistical overview: \n' + str(df.describe()))
    print('\n' + str(df.dtypes))
    


