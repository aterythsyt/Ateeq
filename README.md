# Ateeq World Digital Agency Platform

A modern multi-page website for the Ateeq World digital agency. The project couples a marketing website with an operations-ready admin dashboard and visitor chat.

## Features

- **Multi-page marketing site** with hero messaging, services, portfolio, blog, and contact form.
- **Admin dashboard** (staff login required) summarizing services, projects, blog posts, inquiries, and live chat activity.
- **Secure contact pipeline** that captures inquiries in the database and surfaces them in the dashboard.
- **Live chat widget** for visitors with admin notifications and reply workflow.
- **Responsive UI** leveraging Bootstrap 5, custom styling, and the Ateeq green brand color `#1DBF73`.
- **SEO-ready metadata**, fast-loading CDN assets, and security-conscious Django defaults.

## Project structure

```
.
├── ateeq_world/              # Django project configuration, templates, and static assets
├── apps/website/             # Website app with models, views, urls, and admin customizations
├── manage.py                 # Django management entry point
└── requirements.txt          # Python dependencies
```

## Getting started

1. **Install dependencies**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Apply migrations and create a superuser**

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

3. **Run the development server**

   ```bash
   python manage.py runserver
   ```

4. **Access the site**
   - Public site: <http://127.0.0.1:8000/>
   - Admin dashboard: <http://127.0.0.1:8000/panel/dashboard/> (requires staff login)
   - Django admin: <http://127.0.0.1:8000/admin/>

## Content management

Use the Django admin to manage:

- **Services** — define service descriptions, icons, and call-to-action text.
- **Portfolio projects** — showcase case studies with optional links and highlights.
- **Blog posts** — publish marketing tips and agency updates.
- **Team members** — present the people behind the agency.
- **Inquiries & chat messages** — review contact submissions and conversations.

## Chat operations

Visitors can start a live chat from any page. Messages surface in the dashboard's "Live chat inbox" accordion for staff to review and respond. Replies appear instantly in the visitor widget via AJAX polling.

## Deployment notes

- Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, and `DJANGO_ALLOWED_HOSTS` environment variables for production.
- Configure HTTPS at the reverse proxy layer for transport security.
- Use a robust database (e.g., PostgreSQL) and cache (e.g., Redis) for scalability in production environments.
