import pandas as pd

# shuffle the rows and write a new file with the shuffled rows inside
df = pd.read_csv('csv/edited_dataset.csv', dtype={"author_id": "string"})
shuffled = df.sample(frac=1).reset_index(drop=True)
shuffled.to_csv('edited_shuffled.csv', index=False)