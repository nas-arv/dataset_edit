import pandas as pd
import numpy as np
import re

df = pd.read_csv('csv/merged_edited.csv')

df_columns = df[[
    'rating',
    'is_recommended',
    'total_feedback_count',
    'total_neg_feedback_count',
    'total_pos_feedback_count',
    'skin_tone',
    'skin_type',
    'product_id',
    'product_name',
    'brand_name',
    'price_usd',
    'loves_count',
    'reviews',
    'size',
    'highlights',
    'secondary_category',
    'tertiary_category'
]]

# remove High Tech Tools, Wellness, Value & Gift Sets using secondary_category column
df = df[~df['secondary_category'].isin(['High Tech Tools', 'Wellness', 'Value & Gift Sets'])]

# fill blanks in skin_tone, skin_type with string "other"
df['skin_tone'] = df['skin_tone'].fillna("other")
df['skin_type'] = df['skin_type'].fillna("other")
df['tertiary_category'] = df['tertiary_category'].fillna("Other")
df['highlights'] = df['highlights'].fillna("['Other']")

# fill blanks in is_recommended column judging from the rating
df.loc[df['is_recommended'].isna(), 'is_recommended'] = np.where(
    df.loc[df['is_recommended'].isna(), 'rating'] >= 3,
    1,
    0
)

# fix size to be in ml/grams only, in specific ranges
# standard conversion
oz_to_ml = 29.5735
sizes = np.array([5, 10, 15, 20, 30, 50, 60, 100, 120, 150, 200, 250, 300, 400])

# method to make sizes appear only in specific numeric format in ml
def extract_modify_sizes(text):
    if pd.isna(text):
        return np.nan

    text = text.lower()

    # for multipliers
    multiplier_match = re.search(r'(\d+)\s*[xX]', text)
    multiplier = int(multiplier_match.group(1)) if multiplier_match else 1

    # for ml
    ml_match = re.search(r'([\d.]+)\s*ml', text)
    # for grams
    gr_match = re.search(r'([\d.]+)\s*(g|gr|grams?)', text)
    # for ounce only scenario
    oz_match = re.search(r'([\d.]+)\s*(oz|fl\.?\s*oz)', text)

    if ml_match:
        size = float(ml_match.group(1)) * multiplier
    elif gr_match:
        size = float(gr_match.group(1)) * multiplier
    elif oz_match:
        size = float(oz_match.group(1)) * oz_to_ml * multiplier
    else:
        return np.nan

    # round to nearest size from list
    return sizes[np.abs(sizes - size).argmin()]

# apply method to column
df['size'] = df['size'].apply(extract_modify_sizes)

# finally remove the blanks where no ml appear
df = df[df['size'].notna()]

df.to_csv('merged_edited_columns_without_blank_sizes.csv', index=False)

