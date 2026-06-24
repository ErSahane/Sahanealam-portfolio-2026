# Premium Django Developer Portfolio

A production-ready Django portfolio for a Python Django Full Stack Developer with responsive Bootstrap 5 UI, dark/light mode, blog, projects, testimonials, contact capture, admin management, analytics dashboard, SEO, PWA assets, and GitHub API integration.

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

For MySQL, create a database and update `.env` with `DB_ENGINE=django.db.backends.mysql`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT`.

## Apps And Features

- Dynamic portfolio pages: Home, About, Projects, Blog, Services, Testimonials, Contact, Resume, 404
- Admin-managed projects, categories, skills, blog posts, testimonials, resume, services, and messages
- Search, filtering, project detail pages, blog tags, comments, related posts, reading time
- Contact form validation, honeypot spam protection, database storage, optional email notification
- Newsletter subscription with verification token field
- Visitor tracking and staff dashboard with monthly analytics
- GitHub API endpoint for latest repositories and profile stats
- SEO: sitemap, robots.txt, canonical/Open Graph/Twitter meta tags, schema JSON-LD
- PWA: web manifest, service worker, installable shell, offline-friendly static cache
- Security: environment settings, secure proxy SSL header, HSTS-ready flags, CSRF trusted origins

## Deployment Notes

1. Set `DEBUG=False`, a strong `SECRET_KEY`, production `ALLOWED_HOSTS`, and `CSRF_TRUSTED_ORIGINS`.
2. Configure MySQL and run `python manage.py migrate`.
3. Collect static files with `python manage.py collectstatic`.
4. Serve with Gunicorn/Uvicorn behind Nginx or your platform's WSGI runner.
5. Enable HTTPS before turning on strict HSTS in `settings.py`.
6. Configure SMTP for contact notifications and newsletter verification.
7. Set `GITHUB_USERNAME` to power the GitHub widgets and API.

## Useful URLs

- `/admin/` Django admin
- `/dashboard/` staff analytics dashboard
- `/api/github/` GitHub profile and repository JSON
- `/api/search/?q=django` global search JSON
- `/sitemap.xml` sitemap
- `/robots.txt` robots policy
