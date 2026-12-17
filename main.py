import github_api 
username=input("Enter the GitHub username: ")

profile=github_api.get_profile(username)
if not isinstance(profile, dict):
    print(profile)
    exit()
else:
    print(f"====== GitHub Profile Information for {username} ======")
    print(f"login: {profile.get('login')}")
    print(f"Name: {profile.get('name')}")
    print(f"Bio: {profile.get('bio')}")
    print(f"Followers: {profile.get('followers')}")
    print(f"Following: {profile.get('following')}")
    print(f"Public Repositories: {profile.get('public_repos')}")
    print(f"Location: {profile.get('location')}")

repos=github_api.get_repositories(username)
if not isinstance(repos, list):
    print(repos)
    exit()
if not repos:
    print(f"No repositories found for user {username}.")
       
else:
    print(f"====== Repositories for {username} ======")
    for index, repo in enumerate(repos, start=1):
        print(f"{index}. Repository: {repo.get('name')}")
        print(f"   Description: {repo.get('description')}")
        print(f"   Stars: {repo.get('stargazers_count')}")
        print(f"   Forks: {repo.get('forks_count')}")
        print("-------------------")