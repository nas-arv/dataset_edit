import pandas as pd

df = pd.read_csv('csv_for_use/skincaredataset.csv')

# deduplicate
df_products = df.drop_duplicates(subset=['product_id'], keep='first')

df_products.to_csv('skincaredataset_condensed.csv', index=False)