import pandas as pd
import requests

def load_local_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        print(f"Dataset {file_path} OK.")
        return df
    except Exception as e:
        print(f"Error al leer el fichero local: {e}")
        return pd.DataFrame()

def extract_api_data(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        countries_list = []
        for country in data:
            countries_list.append({
                'country_api': country.get('name', {}).get('common'),
                'region': country.get('region'),
                'population': country.get('population'),
                'area_km2': country.get('area')
            })
        print("API downloaded OK.")
        return pd.DataFrame(countries_list)
    except Exception as e:
        print(f"Error API: {e}")
        return pd.DataFrame()

def clean_and_merge(df_hap, df_api):
    df_hap['Country name'] = df_hap['Country name'].str.strip()
    df_api['country_api'] = df_api['country_api'].str.strip()
    
    correccions = {
        'Taiwan Province of China': 'Taiwan',
        'Hong Kong S.A.R. of China': 'Hong Kong',
        'Congo (Brazzaville)': 'Republic of the Congo',
        'Congo (Kinshasa)': 'DR Congo',
        'Turkiye': 'Turkey',
        'State of Palestine': 'Palestine'
    }
    df_hap['Country name'] = df_hap['Country name'].replace(correccions)
    
    df_merged = pd.merge(df_hap, df_api, left_on='Country name', right_on='country_api', how='left')
    return df_merged

def create_dimension_tables(df_master):
    unique_regions = df_master['region'].dropna().unique()
    df_regions = pd.DataFrame({
        'region_id': range(1, len(unique_regions) + 1),
        'region_name': unique_regions
    })
    region_mapping = dict(zip(df_regions['region_name'], df_regions['region_id']))
    df_master['region_id'] = df_master['region'].map(region_mapping)
    
    df_countries = pd.DataFrame({
        'country_id': range(1, len(df_master) + 1),
        'country_name': df_master['Country name'],
        'region_id': df_master['region_id'],
        'population': df_master['population'],
        'area_km2': df_master['area_km2']
    })
    df_fact = pd.DataFrame({
        'country_id': df_countries['country_id'],
        'happiness_score': df_master['Ladder score'],
        'gdp_per_capita': df_master['Logged GDP per capita'],
        'life_expectancy': df_master['Healthy life expectancy'].fillna(df_master['Healthy life expectancy'].mean()),
        'freedom': df_master['Freedom to make life choices'],
        'corruption': df_master['Perceptions of corruption']
    })
    return df_regions, df_countries, df_fact

def export_to_sql_csv(df_reg, df_count, df_fact):
    try:
        df_reg.to_csv('dim_regions.csv', index=False)
        df_count.to_csv('dim_countries.csv', index=False)
        df_fact.to_csv('fact_happiness.csv', index=False)
        print("Exportación OK.")
    except Exception as e:
        print(f"Error en la exportación: {e}")