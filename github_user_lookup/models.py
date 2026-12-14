from dataclasses import dataclass


@dataclass
class GitHubUser:
    username: str
    name: str | None
    public_repos: int
    followers: int
    profile_url: str
