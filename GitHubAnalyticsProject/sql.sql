create database github_analytics;
use github_analytics;
CREATE TABLE users (
    user_id BIGINT PRIMARY KEY,
    username VARCHAR(100),
    followers INT,
    following INT,
    public_repos INT,
    account_created DATETIME
);
CREATE TABLE repositories (
    repo_id BIGINT PRIMARY KEY,
    user_id BIGINT,
    repo_name VARCHAR(200),
    stars INT,
    forks INT,
    language VARCHAR(100),
    created_at DATETIME,
    updated_at DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);



select * from repositories;
select * from users