import requests

from github_user_lookup.models import GitHubUser


def get_github_user(username: str) -> GitHubUser:
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

    except requests.exceptions.HTTPError as error:
        if response.status_code == 404:
            raise ValueError(f"GitHub user '{username}' was not found.") from error
        raise

    except requests.exceptions.ConnectionError as error:
        raise ConnectionError(
            "Could not connect to GitHub. Check your internet."
        ) from error

    except requests.exceptions.Timeout as error:
        raise TimeoutError("GitHub request timed out. Please try again.") from error

    data = response.json()

    return GitHubUser(
        username=data["login"],
        name=data["name"],
        public_repos=data["public_repos"],
        followers=data["followers"],
        profile_url=data["html_url"],
    )
