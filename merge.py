import pandas as pd

shuffled_csv = pd.read_csv('csv/edited_shuffled.csv', dtype={"author_id": "string"})
products_csv = pd.read_csv('csv/product_info.csv')

products_csv_columns = products_csv[[
    'product_id',
    'loves_count',
    'reviews',
    'size',
    'variation_type',
    'variation_value',
    'variation_desc',
    'limited_edition',
    'new',
    'highlights',
    'primary_category',
    'secondary_category',
    'tertiary_category'
]]

merged_csv = shuffled_csv.merge(products_csv_columns, on=['product_id'], how='left', validate='m:1')

merged_csv.to_csv('merged_edited.csv', index=False)