# NEXUS — Workshop & Speaker Portal

A Django web portal for postgraduate department workshops, proposals, speaker details, participant registration and coordinator CRUD.

## Local setup (Windows)
1. Install Python 3.10+.
2. `python -m venv venv`
3. Activate: `venv\Scripts\activate`
4. `pip install -r requirements.txt`
5. `python manage.py makemigrations accounts workshops registrations`
6. `python manage.py migrate`
7. `python manage.py createsuperuser` (make this account staff if it should manage workshops; Django asks for superuser privileges)
8. `python manage.py runserver`
9. Visit http://127.0.0.1:8000/

Coordinator CRUD is restricted to authenticated staff users. Proposals can be submitted by authenticated participants; staff can review/approve them. Participants can register for workshops while seats remain, and duplicate registrations are blocked.

## Git
`git init`, `git add .`, `git commit -m "Initial NEXUS portal"`, then create a remote repo and follow GitHub's instructions to push.

## Render deployment notes
Use a Python web service. Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`. Start command: `gunicorn workshop_portal.wsgi:application`. Set `DEBUG=False`, `SECRET_KEY`, `ALLOWED_HOSTS` and `DATABASE_URL` (a managed PostgreSQL database recommended). This starter uses local media storage; for production uploads, configure persistent or object storage (e.g. S3-compatible storage) rather than ephemeral service disk. Create a staff account after deployment through a secure shell/console if available. Never commit secrets.

## Evaluation checklist
- responsive design + client and server validation
- template inheritance, CSRF, dynamic context and status badges
- ORM workshop create/read/update/delete (staff)
- signup/login/logout, photo validation/replacement
- catalogue pagination (5/page), page handling
- proposal submission, staff review, seat registration and duplicate prevention

## Populate the workshop catalogue (sample data)
After running migrations, execute:
`python manage.py seed_workshops`
This adds 50 upcoming sample sessions so the homepage, catalogue and pagination can be demonstrated. The command is safe to rerun; it will not duplicate the same sample titles.


## Pagination demonstration data
The `seed_workshops` command creates 50 upcoming workshops, making it possible to demonstrate page numbers, previous/next controls, and five records per page. The sample sessions use future dates relative to the day the command is run.


## Repair/update sample workshop records (50)
Run `python manage.py seed_workshops` after `python manage.py migrate`. The corrected command inserts 50 distinct future workshops and cleans up the malformed placeholder title from the earlier build. Catalogue pagination is 5 records per page.
