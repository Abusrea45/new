# Cravely — Django Recipe Finder

Cravely is a Django 5.2 LTS recipe finder. Django's SQLite database is the only backend. The front end uses plain HTML, CSS and vanilla JavaScript.

## Run locally

1. Activate the virtual environment in `.venv`.
2. Install dependencies with `python -m pip install -r requirements.txt`.
3. Run `python manage.py migrate`.
4. Run `python manage.py runserver`.
5. Open `http://127.0.0.1:8000/`.

The included `db.sqlite3` contains the course database. A clean copy can be initialized with `python manage.py migrate`.

## Project structure

- `config` — Django project settings and root URLs.
- `accounts` — custom `User` model, sign-up, login and POST logout.
- `recipes` — recipe, ingredient and favorite models, forms, views and URLs.
- `templates` — shared `base.html`, `_navbar.html`, authentication and recipe pages.
- `static` — Phase 1 CSS and images plus `js/validation.js`.
- `migrations` — database schema and course-data migrations.

## Roles and pages

The two roles are `user` and `admin`. Users can browse recipes, view details and manage favorites. Administrators can add, edit and delete recipes. Administrators share one catalogue, and every recipe retains `created_by`; this is a deliberate assumption.

The eight page flows are home, sign-up, login, user browse/search, recipe details, favorites, administrator recipe list, and add/edit recipe. Delete uses a separate POST confirmation page.

## Database behavior

- `Recipe.created_by` uses `PROTECT` because a recipe's creator must remain identifiable and a user should not be deleted while owning recipes.
- `Ingredient.recipe` and `Favorite.recipe` use `CASCADE`, so deleting a recipe deletes its ingredient rows and favorite records.
- `Favorite.user` uses `CASCADE`, because favorites belong to a user and should disappear when that user is removed.
- `Favorite` has a database uniqueness constraint on `(user, recipe)`.
- Recipe names use a database `Lower('name')` uniqueness constraint. Forms also check case-insensitive uniqueness for friendly errors.
- Username and email have database case-insensitive uniqueness constraints.
- All administrators share one catalogue and can edit any recipe. `created_by` remains stored for attribution.

## Validation and security

All POST forms use Django `Form`/`ModelForm`, CSRF protection and server-side validation. JavaScript performs the Phase 2 client-side checks and availability lookups, but never stores data or decides permissions. Availability endpoints return only `{taken: true|false}`.

The custom password validator requires at least eight characters, an uppercase letter, a lowercase letter and a digit. Django hashes passwords. Sessions are database-backed and expire when the browser closes. Role checks are server-side.

## Assumptions

- The Phase 2 “description and instructions” field is represented by one required `Recipe.description` field because the Phase 1/2 project table had one description field.
- A recipe must have at least one ingredient, and duplicate ingredient names are rejected case-insensitively.
- Quantity is required text, with no unit-specific parsing.
- The database is SQLite and `DEBUG = True` is accepted for this course project.
- Course values are exactly Appetizer, Main Course and Dessert.
- The initial eight recipes are seeded into the database by a migration. The old browser `localStorage` records are intentionally not imported because Phase 3 uses database-backed data only.
- The migration creates a course inspection superuser named `admin` with password `Admin123`.
