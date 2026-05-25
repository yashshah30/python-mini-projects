import requests

username = input("Enter GIthub username:")

url = f'https://api.github.com/users/{username}/repos'

response = requests.get(url)

data = response.json()

for repo in data:
    print("Repo name:", repo["name"])
    print("language:", repo["language"])
    print("stars:", repo["stargazers_count"])
    