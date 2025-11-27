import mysql.connector
from mysql.connector import Error

def execute_sql_script(connection, script_path):
    try:
        with open(script_path, 'r') as file:
            sql_script = file.read()
            cursor = connection.cursor()
            for statement in sql_script.split(";"):
                if statement.strip():
                    cursor.execute(statement)
            connection.commit()
            print(f"Successfully executed {script_path}")

    except Exception as e:
        print(f"Failed to excute {script_path}: {e}")


def main():
    
    host = 'localhost'
    user = 'root'
    password = 'Decatur7'

    database_name = 'housing_database'

    create_table_script = "create_table.sql"
    insert_data_script = "insert_data.sql"

    try:
        connection = mysql.connector.connect(
            host = host,
            password = 'Decatur7',
            user = user   
        )

        if connection.is_connected():
            print("Connected to MySQL server")

            cursor = connection.cursor()

            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")

            connection.database = database_name

            execute_sql_script(connection, create_table_script)
            execute_sql_script(connection, insert_data_script)
    except Error as e:
        print(f"Error: {e}")

    finally:
        if connection.is_connected():
            connection.close()
        print("Closed connection to MySQL server")

if __name__ == "__main__":
    main()


    