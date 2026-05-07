import data_utils as du

df_hap = du.load_local_csv('WHR2023.csv')
url_api = "https://restcountries.com/v3.1/all?fields=name,region,population,area"
df_api = du.extract_api_data(url_api)

df_master = du.clean_and_merge(df_hap, df_api)

df_regions, df_countries, df_fact = du.create_dimension_tables(df_master)

du.export_to_sql_csv(df_regions, df_countries, df_fact)

