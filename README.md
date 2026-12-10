
# Internship Practice

## Monday – Python Fundamentals

- Set up Python development environment using `uv`.
- Learned variables, built-in data types and operators.
- Practiced conditional statements and loops.
- Learned functions, parameters, arguments and return values.
- Practiced basic Git commands and repository management.

## Tuesday – Python Data Structures and Problem Solving

- Learned lists, tuples, sets and dictionaries.
- Practiced string methods and operations.
- Worked with list and dictionary comprehensions.
- Learned file handling and exception handling.
- Practiced modules and imports.
- Completed Python exercises involving data structures and problem-solving.

## Wednesday – Type Hints and Static Type Checking

- Learned type hints and annotations for variables, function parameters and return values.
- Practiced Union, Optional and collection types.
- Learned Generics and TypeVar.
- Explored structured data using dataclasses and TypedDict.
- Installed and practiced static type checking using mypy.
- Added type hints to previous exercises and fixed type-related errors.
- Successfully checked 14 Python source files using mypy.

### Bugs and Surprises Found

1. Mypy detected a dictionary return type mismatch where the inferred type was broader than the expected return type.
2. Mypy detected variables being reassigned to different data types, such as a set to a list and a list to a dictionary.


## Thursday – Packages, Package Management and Git Workflow

### Topics Covered

- **Python Packages:** Learned the difference between standard library modules and third-party packages.
- **Package Management:** Explored `pip`, virtual environments (`venv`), and dependency isolation.
- **uv:** Practiced package management using `uv`, including `uv add`, `uv run`, and `uv sync`.
- **Project Configuration:** Understood `pyproject.toml`, dependency management, version constraints, and `uv.lock`.
- **Third-party Libraries:** Installed and used the `requests` library to make HTTP requests to the GitHub API.
- **Project Structure:** Reviewed Python project organization and how imports work.
- **Git Branching:** Learned to create, switch, and manage branches.
- **GitHub Workflow:** Practiced pushing local branches to GitHub.
- **Merging:** Learned to merge branches and synchronize changes.
- **Merge Conflicts:** Created and manually resolved an intentional merge conflict.
- **Pull Requests:** Learned how Pull Requests support code reviews and collaborative development.
- **.gitignore:** Learned to exclude unnecessary files such as virtual environments, Python cache files, and environment variables from version control.

### Practical Work

- Created and pushed a `thursday-practice` branch.
- Practiced committing and pushing changes to GitHub.
- Successfully merged a feature branch into `master`.
- Created and resolved a Git merge conflict.
- Explored local and remote branch management.
- Created a `.gitignore` file for the project.
