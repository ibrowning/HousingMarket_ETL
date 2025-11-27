import pandas as pd
import numpy as np

df = pd.read_csv("data.csv")

insert_statements = []

table_name = 'housing_data'

unique_size_ranks = {}

def escape_sql_string(value):
    return value.replace("'","''")

def generate_insert_statement(row):
    values = []
    
    for value in row:
        if pd.isnull(value):
            values.append("NULL")
        elif isinstance(value, np.integer):
            values.append(str(value))
        elif isinstance(value, np.floating):
            values.append(f"{value:.2f}")
        else:
            escaped_value = escape_sql_string(value)
            values.append(f"'{escaped_value}'")
 
    return f"INSERT INTO {table_name} VALUES({','.join(values)});"

for index, row in df.iterrows():
    size_rank = row["SizeRank"]

    if size_rank in unique_size_ranks:
       new_size_rank = unique_size_ranks[size_rank] + 1
       unique_size_ranks[size_rank] = new_size_rank
       size_rank = new_size_rank
       df.at[index, "SizeRank"] = new_size_rank
    else:
        unique_size_ranks[size_rank] = size_rank

    insert_statements.append(generate_insert_statement(df.loc[index]))

with open("insert_data.sql", "w") as file:
    for statement in insert_statements:
        file.write(statement + "\n")

print("Successfully generated sql script in 'insert_data.sql'")