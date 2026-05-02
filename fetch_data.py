import requests
import mysql.connector

API_KEY = "c34ea26fbf6c9bf830bc79e0659a3166"

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="aashif@1905",
    database="de_project"
)
cursor = conn.cursor()

# Fetch Premier League standings
url = "https://v3.football.api-sports.io/standings"
headers = {
    "x-apisports-key": API_KEY
}
params = {
    "league": 39,  # Premier League
    "season": 2024
}

response = requests.get(url, headers=headers, params=params)
data = response.json()

standings = data["response"][0]["league"]["standings"][0]

for team in standings:
    name = team["team"]["name"]
    rank = team["rank"]
    played = team["all"]["played"]
    won = team["all"]["win"]
    drawn = team["all"]["draw"]
    lost = team["all"]["lose"]
    goals_for = team["all"]["goals"]["for"]
    goals_against = team["all"]["goals"]["against"]
    points = team["points"]

    cursor.execute("""
        INSERT INTO raw_standings 
        (team_name, rank_position, played, won, drawn, lost, goals_for, goals_against, points)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (name, rank, played, won, drawn, lost, goals_for, goals_against, points))

conn.commit()
cursor.close()
conn.close()

print("Data fetched and stored successfully!")