from github_user_lookup.github_api import get_github_user


def main() -> None:
    username = input("Enter GitHub username: ").strip()

    while not username:
        print("Username cannot be empty. Please try again.")
        username = input("Enter GitHub username: ").strip()

    try:
        user = get_github_user(username)

    except ValueError as error:
        print(f"Error: {error}")
        return

    except (ConnectionError, TimeoutError) as error:
        print(f"Network error: {error}")
        return

    print("\n========== GITHUB USER PROFILE ==========")
    print(f"Name: {user.name or 'Not provided'}")
    print(f"Username: {user.username}")
    print(f"Public repositories: {user.public_repos}")
    print(f"Followers: {user.followers}")
    print(f"Profile: {user.profile_url}")
    print("=========================================")


if __name__ == "__main__":
    main()
