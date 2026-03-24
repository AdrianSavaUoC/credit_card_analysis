'''
Created on 23 Mar 2026

@author: adisa
'''

import sys
from analysis_angine.processor import load_and_clean_data, adjust_display, initial_overview

def check_setup():
    print(f"Credit Card Frauds Analysis/Detection Project Started.")
    print(f"Running Python version: {sys.version}")

if __name__ == "__main__":
    check_setup()
    
    card_transactions = load_and_clean_data()
    adjust_display()    
    
    print(card_transactions.head(30))
    
    print('Initial Overview: \n' + str(initial_overview()))
    
    
    
    