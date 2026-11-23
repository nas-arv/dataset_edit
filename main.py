import pandas as pd

def select_random_rows(input_file, n):
    df = pd.read_csv(input_file, dtype={"author_id": "string"})

    if len(df) < n:
        raise ValueError("the number of rows in the input file is less than n")

    random_rows = df.sample(n)
    return random_rows

input_file1 = "reviews_0-250.csv"
input_file2 = "reviews_250-500.csv"
input_file3 = "reviews_500-750.csv"
input_file4 = "reviews_750-1250.csv"
input_file5 = "reviews_1250-end.csv"
output_file = "csv/edited_dataset.csv"
n1_4 = 100000 # for the input files from 1-4, because they have more than 100k reviews
n5 = 40000 # for the 5th input file, because it has less than 100k reviews

# collect random rows from all files using select_random_rows function
random_rows1 = select_random_rows(input_file1, n1_4)
random_rows2 = select_random_rows(input_file2, n1_4)
random_rows3 = select_random_rows(input_file3, n1_4)
random_rows4 = select_random_rows(input_file4, n1_4)
random_rows5 = select_random_rows(input_file5, n5)

# combine all selected random rows together
total_random_rows = pd.concat([random_rows1, random_rows2, random_rows3, random_rows4, random_rows5])
# write the total random rows to the new file
total_random_rows.to_csv("edited_dataset.csv", index=False)



