# Lesson: Using `uv` for Django Projects

## The Issue
When initializing a new Python project with `uv init .`, by default, `uv` assumes you are building a Python package (a reusable library that could be published to PyPI). Because of this, it automatically sets up a `[build-system]` and `[project.scripts]` section in your `pyproject.toml`.

When we created a `src` directory for our production Django structure, `uv`'s build system got confused. It saw the `src` layout and immediately tried to look for a Python package matching our project name (e.g., `src/backend/__init__.py`). Because our Django code was inside `src/core` instead, `uv` threw this error when we tried to install a package:

```text
Expected a Python module at: src\backend\__init__.py
```

## The Solution
A Django web application is typically a standalone application, not a publishable Python library. Therefore, it doesn't need to be "built" by a build system like `uv_build`. We just want `uv` to act as an incredibly fast dependency and virtual environment manager!

To fix this, we simply remove the build system instructions from `pyproject.toml`. 

**Remove these lines:**
```toml
[project.scripts]
backend = "backend:main"

[build-system]
requires = ["uv_build>=0.12.5,<0.13.0"]
build-backend = "uv_build"
```

Once these lines are deleted, `uv` stops trying to package your project and you can freely run `uv add <package-name>` (like `uv add psycopg-binary`) without any issues!
