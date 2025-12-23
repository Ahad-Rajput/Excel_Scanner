import pandas as pd
from scr.utils.fuzzy_utils import fuzzy_cluster_names, choose_representatives, create_mapping

def load_data(file_path="ChildData.xlsx"):
    df = pd.read_excel(file_path, header=1)
    return df

def process_team_names(df):
    unique_names = df['Team Name'].unique()
    groups = fuzzy_cluster_names(unique_names, threshold=80)
    name_counts = df['Team Name'].value_counts()
    groups = choose_representatives(groups, name_counts)
    mapping = create_mapping(groups)
    df['Team Name'] = df['Team Name'].replace(mapping)
    return df

def get_team_summary(df):
    summary = df.groupby('Team No').agg({'Team Name': 'first', 'Team No': 'size'}).rename(columns={'Team No': 'Record Count'})
    return summary

def process_incharge_names(df):
    incharge_mapping = {
        'Shakila': 'Shakila',
        'Shakeela': 'Shakila',
        'shakila': 'Shakila',
        'APi Ruksana': 'Ruksana',
        'Rukhsana Akhtar': 'Ruksana',
        'Rukhsaina': 'Ruksana',
        'Rhuksana kosar': 'Ruksana',
        'Rukhsana': 'Ruksana',
        'Ruksana': 'Ruksana',
        'Hafiz': 'Hafeez',
        'M hafeez': 'Hafeez',
        'Muhammad hafeez': 'Hafeez',
        'm hafeez': 'Hafeez',
        'Hafiaz': 'Hafeez',
        'Hafiza': 'Hafeez',
        'Hafeez': 'Hafeez',
        'M Haafeez': 'Hafeez',
        'Javaid Iqbal': 'Javaid Iqbal',
        'Javed Iqbal': 'Javaid Iqbal',
        'Javed iqbal': 'Javaid Iqbal',
        'Javed': 'Javaid Iqbal',
        'Aurangzab': 'Aurangzab'
    }
    df['Area Incharge Name'] = df['Area Incharge Name'].map(incharge_mapping).fillna('Other')
    return df

def get_incharge_counts(df):
    incharge_counts = df[df['Area Incharge Name'] != 'Other']['Area Incharge Name'].value_counts().sort_values(ascending=False)
    return incharge_counts

def get_total_records(df):
    return len(df)