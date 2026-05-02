import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="aashif@1905",
    database="de_project"
)

# Read raw data
df = pd.read_sql("SELECT * FROM raw_standings", conn)

# Transform 1 — Add goal difference column
df["goal_difference"] = df["goals_for"] - df["goals_against"]

# Transform 2 — Add form rating
def form_rating(row):
    if row["points"] >= 70:
        return "Excellent"
    elif row["points"] >= 50:
        return "Good"
    elif row["points"] >= 35:
        return "Average"
    else:
        return "Poor"

df["form_rating"] = df.apply(form_rating, axis=1)

# Transform 3 — Win percentage
df["win_percentage"] = round((df["won"] / df["played"]) * 100, 1)

# Save transformed data back to MySQL
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS transformed_standings (
        id INT AUTO_INCREMENT PRIMARY KEY,
        team_name VARCHAR(100),
        rank_position INT,
        points INT,
        goal_difference INT,
        win_percentage FLOAT,
        form_rating VARCHAR(20)
    )
""")

for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO transformed_standings
        (team_name, rank_position, points, goal_difference, win_percentage, form_rating)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (row["team_name"], row["rank_position"], row["points"],
          row["goal_difference"], row["win_percentage"], row["form_rating"]))

conn.commit()
cursor.close()
conn.close()

print("Transformation complete!")
print(df[["team_name", "points", "goal_difference", "win_percentage", "form_rating"]])