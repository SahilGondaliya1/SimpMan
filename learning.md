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


---

## Lesson: Custom User Model Reverse Accessor Clash (fields.E304)

### The Issue
When you create a custom user model (inheriting from `AbstractBaseUser` and `PermissionsMixin`) and try to run `makemigrations`, you might see a massive wall of errors like this:
```text
auth.User.groups: (fields.E304) Reverse accessor 'Group.user_set' for 'auth.User.groups' clashes with reverse accessor for 'users.User.groups'.
...
```

### Why it Happens
Django's built-in `auth.User` model has a relationship to the `Group` and `Permission` models. Because you created a *new* user model (`users.User`) that also inherits from `PermissionsMixin`, it *also* tries to create a relationship to `Group` and `Permission` using the exact same reverse accessor names (`user_set`). 

Because you forgot to tell Django that *your* user model is the new boss, Django thinks both models are active at the same time and they clash!

### The Solution
You simply need to tell Django to swap out the default `auth.User` for your new `users.User`.

Go to your **`base.py`** settings file and add this line anywhere (usually at the bottom):
```python
AUTH_USER_MODEL = 'users.User'
```
*(Note: It is `'app_label.ModelName'`, which is why it is `'users.User'` and not `'apps.users.User'`)*

Once you add that line, Django shuts off the default `auth.User`, the clash disappears, and `python manage.py makemigrations` will run successfully!
