
import pandas as pd

df = pd.read_csv("data.csv")

table_name = 'housing_data'

type_mapping = {
    "int64": "INT",
    "float64": "DECIMAL(10, 2)",
    "object": "VARCHAR(255)"
}


sql = f"CREATE TABLE {table_name}(\n"

for index, col in enumerate(df.columns):
    dtype = str(df[col].dtype)
    sql_type = type_mapping.get(dtype, "VARCHAR(255)")

    if index == 1:
        sql += f"`{col}` {sql_type} PRIMARY KEY,\n"
    else:
        sql += f"`{col}` {sql_type},\n"

sql = sql.rstrip(",\n") + "\n);"

with open("create_table.sql", "w") as file:
    file.write(sql)

print("Successfully created sql script in 'create_table.sql'")
