import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="aashif@1905",
    database="de_project"
)

df = pd.read_sql("SELECT * FROM transformed_standings", conn)
df.to_csv("standings.csv", index=False)

print("CSV exported successfully!")