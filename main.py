import pandas as pd
import numpy as np
import sklearn

#for encoding 
def load_movies(file_path):
    return pd.read_csv(file_path, sep='::', engine='python', encoding='latin-1', header=None, names=['MovieID', 'Title', 'Genres'])

def load_ratings(file_path):
    return pd.read_csv(file_path, sep='::', engine='python', encoding='latin-1', header=None, names=['UserID', 'MovieID', 'Rating', 'Timestamp'])

def load_users(file_path):
    return pd.read_csv(file_path, sep='::', engine='python', encoding='latin-1', header=None, names=['UserID', 'Gender', 'Age', 'Occupation', 'Zip-code'])
