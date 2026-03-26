import requests
import os
import mysql.connector
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

token = os.getenv("GITHUB_TOKEN")

headers = {
    "Authorization": f"token {token}"
}

# Take multiple usernames
usernames_input = input("Enter GitHub usernames (comma separated): ")
usernames = [u.strip() for u in usernames_input.split(",")]

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="github_analytics"
)

cursor = db.cursor()

for username in usernames:

    print(f"Fetching data for {username}...")

    # Fetch User Info
    user_url = f"https://api.github.com/users/{username}"
    user_response = requests.get(user_url, headers=headers)

    if user_response.status_code != 200:
        print(f"Error fetching data for {username}")
        continue

    user_data = user_response.json()

    # Insert user data
    cursor.execute("""
        INSERT INTO users (user_id, username, followers, following, public_repos, account_created)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        followers=%s, following=%s, public_repos=%s
    """, (
        user_data["id"],
        user_data["login"],
        user_data["followers"],
        user_data["following"],
        user_data["public_repos"],
        datetime.strptime(user_data["created_at"], "%Y-%m-%dT%H:%M:%SZ"),
        user_data["followers"],
        user_data["following"],
        user_data["public_repos"]
    ))

    # Fetch Repositories
    repo_url = f"https://api.github.com/users/{username}/repos"
    repo_response = requests.get(repo_url, headers=headers)
    repos = repo_response.json()

    for repo in repos:
        cursor.execute("""
            INSERT INTO repositories (repo_id, user_id, repo_name, stars, forks, language, created_at, updated_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
            stars=%s, forks=%s, updated_at=%s
        """, (
            repo["id"],
            user_data["id"],
            repo["name"],
            repo["stargazers_count"],
            repo["forks_count"],
            repo["language"],
            datetime.strptime(repo["created_at"], "%Y-%m-%dT%H:%M:%SZ"),
            datetime.strptime(repo["updated_at"], "%Y-%m-%dT%H:%M:%SZ"),
            repo["stargazers_count"],
            repo["forks_count"],
            datetime.strptime(repo["updated_at"], "%Y-%m-%dT%H:%M:%SZ")
        ))

db.commit()
cursor.close()
db.close()

print("✅ Data for all users stored successfully in MySQL!")