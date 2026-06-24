from django.core.management.base import BaseCommand

from portfolio.models import (
    BlogCategory,
    BlogPost,
    Project,
    ProjectCategory,
    Service,
    Skill,
    SkillCategory,
    Tag,
    Testimonial,
)


class Command(BaseCommand):
    help = "Seed the portfolio with polished starter content."

    def handle(self, *args, **options):
        backend, _ = SkillCategory.objects.get_or_create(name="Backend", defaults={"order": 1})
        frontend, _ = SkillCategory.objects.get_or_create(name="Frontend", defaults={"order": 2})
        ops, _ = SkillCategory.objects.get_or_create(name="DevOps & Data", defaults={"order": 3})
        skills = [
            (backend, "Python", 95, "fa-brands fa-python"),
            (backend, "Django", 94, "fa-solid fa-leaf"),
            (backend, "Django REST Framework", 90, "fa-solid fa-network-wired"),
            (backend, "API Development", 92, "fa-solid fa-plug"),
            (frontend, "HTML5", 92, "fa-brands fa-html5"),
            (frontend, "CSS3", 88, "fa-brands fa-css3-alt"),
            (frontend, "Bootstrap 5", 90, "fa-brands fa-bootstrap"),
            (frontend, "JavaScript", 84, "fa-brands fa-js"),
            (ops, "MySQL", 88, "fa-solid fa-database"),
            (ops, "PostgreSQL", 84, "fa-solid fa-database"),
            (ops, "Git", 90, "fa-brands fa-git-alt"),
            (ops, "GitHub", 91, "fa-brands fa-github"),
            (ops, "Linux", 82, "fa-brands fa-linux"),
        ]
        for index, (category, name, level, icon) in enumerate(skills, start=1):
            Skill.objects.get_or_create(category=category, name=name, defaults={"level": level, "icon_class": icon, "order": index})

        web, _ = ProjectCategory.objects.get_or_create(name="Web Apps")
        api, _ = ProjectCategory.objects.get_or_create(name="API Platforms")
        projects = [
            ("SaaS Analytics Dashboard", web, "Django, DRF, MySQL, Bootstrap 5, Chart.js"),
            ("Ecommerce API Suite", api, "Django REST Framework, PostgreSQL, JWT, Redis"),
            ("Portfolio CMS Engine", web, "Django, MySQL, Bootstrap 5, SEO, PWA"),
        ]
        for title, category, tech in projects:
            Project.objects.get_or_create(
                title=title,
                defaults={
                    "category": category,
                    "technologies": tech,
                    "summary": "Production-ready Django build with polished UX, admin workflows, and measurable performance.",
                    "description": "A scalable Django project featuring authenticated admin operations, optimized database queries, responsive templates, analytics, and deployment-focused settings.",
                    "github_url": "https://github.com/octocat",
                    "live_url": "https://example.com",
                    "is_featured": True,
                },
            )

        service_data = [
            ("Web Development", "fa-solid fa-laptop-code"),
            ("Django Development", "fa-solid fa-leaf"),
            ("REST API Development", "fa-solid fa-network-wired"),
            ("Database Design", "fa-solid fa-database"),
            ("Website Optimization", "fa-solid fa-gauge-high"),
            ("Deployment Services", "fa-solid fa-cloud-arrow-up"),
        ]
        for index, (title, icon) in enumerate(service_data, start=1):
            Service.objects.get_or_create(
                title=title,
                defaults={
                    "icon_class": icon,
                    "summary": f"Reliable {title.lower()} for modern businesses.",
                    "description": f"Professional {title.lower()} with clean architecture, responsive UX, security, and deployment readiness.",
                    "order": index,
                },
            )

        category, _ = BlogCategory.objects.get_or_create(name="Django")
        tag, _ = Tag.objects.get_or_create(name="Performance")
        post, _ = BlogPost.objects.get_or_create(
            title="How I Build Production Django Apps",
            defaults={
                "category": category,
                "excerpt": "A practical overview of structure, security, performance, and deployment choices for Django projects.",
                "content": "<p>Production Django work starts with clear models, safe settings, efficient templates, and a deployment path that is understood from day one.</p>",
                "is_featured": True,
            },
        )
        post.tags.add(tag)

        Testimonial.objects.get_or_create(
            name="Aarav Sharma",
            defaults={
                "role": "Founder",
                "company": "BrightOps",
                "review": "The Django dashboard was clean, fast, and easy for our team to manage from day one.",
                "rating": 5,
            },
        )
        self.stdout.write(self.style.SUCCESS("Portfolio starter content created."))
