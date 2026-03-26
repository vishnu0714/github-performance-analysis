# 🚀 GitHub Performance Analysis

## 📌 Overview
This project analyzes GitHub developer performance using GitHub API, stores data in MySQL, and visualizes insights using Power BI.

---

## 🔧 Tech Stack
- Python
- MySQL
- Power BI
- GitHub REST API

---

## ⚙️ Features
- Fetch GitHub user & repository data
- Store structured data in MySQL
- Analyze developer performance
- Visualize insights using Power BI dashboard

---

## 📂 Project Structure


---

## 🛠️ Setup Instructions

### 1. Clone Repository

### 2. Install Dependencies

### 3. Create `.env` file

### 4. Run Project


# 📄 5. `.env` (⚠️ LOCAL ONLY – DO NOT UPLOAD)

```env
GITHUB_TOKEN=your_new_token_here

---

##🗄️ Database Setup

'''sql
CREATE DATABASE github_analytics;

USE github_analytics;

CREATE TABLE users (
    user_id INT PRIMARY KEY,
    username VARCHAR(255),
    followers INT,
    following INT,
    public_repos INT,
    account_created DATETIME
);

CREATE TABLE repositories (
    repo_id INT PRIMARY KEY,
    user_id INT,
    repo_name VARCHAR(255),
    stars INT,
    forks INT,
    language VARCHAR(100),
    created_at DATETIME,
    updated_at DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);'''