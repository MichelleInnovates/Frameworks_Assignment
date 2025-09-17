"""
analysis.py
Utility functions for loading, cleaning, and analyzing the CORD-19 metadata dataset.
"""

import pandas as pd

def load_data(file_path="metadata.csv"):
    """
    Load the CORD-19 metadata dataset.
    """
    try:
        df = pd.read_csv(file_path, low_memory=False)
        return df
    except FileNotFoundError:
        raise FileNotFoundError("❌ Could not find metadata.csv. Please place it in the same folder.")

def clean_data(df):
    """
    Clean the dataset:
    - Convert publish_time to datetime
    - Drop missing titles
    - Fill missing journals with 'Unknown'
    - Add extra columns: title_length, abstract_length, year
    """
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df = df.dropna(subset=['title'])
    df['journal'] = df['journal'].fillna("Unknown")
    df['title_length'] = df['title'].apply(lambda x: len(str(x).split()))
    df['abstract_length'] = df['abstract'].apply(lambda x: len(str(x).split()) if pd.notnull(x) else 0)
    df['year'] = df['publish_time'].dt.year
    return df

def get_publications_per_year(df):
    """Return number of publications grouped by year."""
    return df.groupby("year").size().reset_index(name="count")

def get_top_journals(df, top_n=10):
    """Return top N journals by number of publications."""
    return df['journal'].value_counts().head(top_n)
