
# GitHub User Lookup CLI

A simple command-line application that fetches public GitHub user information using the GitHub REST API.

## Features

- Search for a GitHub user by username.
- Display the user's name and username.
- Show public repository and follower counts.
- Provide a link to the user's GitHub profile.
- Handle invalid usernames and network errors.
- Prompt again if the username is empty.

## Technologies Used

- Python
- Requests
- GitHub REST API

## Requirements

Python and uv must be installed.

## Installation

Clone the repository and navigate to the project directory.

Install dependencies:

```bash
uv sync
```

## Usage

From the repository root, run:

```bash
uv run python -m github_user_lookup.main
```

Enter a GitHub username when prompted.

## Example

```text
Enter GitHub username: torvalds

========== GITHUB USER PROFILE ==========
Name: Linus Torvalds
Username: torvalds
Public repositories: 13
Followers: ...
Profile: https://github.com/torvalds
=========================================
```

## API

This project uses the public GitHub Users API:

https://api.github.com/users/{username}
