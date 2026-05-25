import requests

username = input("Enter GitHub username: ")

url = f"https://api.github.com/users/{username}"


response = requests.get(url)

data = response.json()

if response.status_code == 200:
    print("\nGitHub Profile Info")
    print("Name:", data.get("name"))
    print("Bio:", data.get("bio"))
    print("Followers:", data.get("followers"))
    print("Public Repos:", data.get("public_repos"))
    print("following:", data.get("following"))
    print("account created date:", data.get("created_at"))
    print("-------------------")
else:
    print("User not found")