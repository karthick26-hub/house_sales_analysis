import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('mysql+pymysql://root:root1234@localhost/house_sales_analysis')

df = pd.read_csv('cleaned_house_sales.csv')

df.to_sql('cleaned_house_sales', engine, if_exists='replace', index=False)

print('data loaded')
