from datetime import timedelta

from django.conf import settings
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.core.mail import send_mail
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

import requests
from django.http import JsonResponse
from django.conf import settings

from .forms import BlogCommentForm, ContactForm, NewsletterForm
from .models import (
    BlogCategory,
    BlogPost,
    ContactMessage,
    Project,
    ProjectCategory,
    Resume,
    Service,
    SkillCategory,
    Testimonial,
    VisitorEvent,
)


def home(request):
    return render(
        request,
        "home.html",
        {
            "featured_projects": Project.objects.filter(is_featured=True)[:3],
            "featured_posts": BlogPost.objects.filter(is_published=True, is_featured=True)[:3],
            "skills": SkillCategory.objects.prefetch_related("skills"),
            "testimonials": Testimonial.objects.filter(is_featured=True)[:3],
            "services": Service.objects.all()[:6],
        },
    )


def about(request):
    return render(request, "about.html", {"skills": SkillCategory.objects.prefetch_related("skills")})


def projects(request):
    query = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "").strip()
    tech = request.GET.get("tech", "").strip()
    project_list = Project.objects.select_related("category")
    if query:
        project_list = project_list.filter(Q(title__icontains=query) | Q(summary__icontains=query))
    if category_slug:
        project_list = project_list.filter(category__slug=category_slug)
    if tech:
        project_list = project_list.filter(technologies__icontains=tech)
    paginator = Paginator(project_list, 6)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(
        request,
        "projects.html",
        {"page_obj": page_obj, "categories": ProjectCategory.objects.all(), "query": query, "tech": tech},
    )


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    Project.objects.filter(pk=project.pk).update(views=project.views + 1)
    related = Project.objects.filter(category=project.category).exclude(pk=project.pk)[:3]
    return render(request, "project_detail.html", {"project": project, "related_projects": related})


def blog(request):
    query = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "").strip()
    post_list = BlogPost.objects.filter(is_published=True).select_related("category").prefetch_related("tags")
    if query:
        post_list = post_list.filter(Q(title__icontains=query) | Q(excerpt__icontains=query) | Q(content__icontains=query))
    if category_slug:
        post_list = post_list.filter(category__slug=category_slug)
    paginator = Paginator(post_list, 6)
    return render(
        request,
        "blog.html",
        {
            "page_obj": paginator.get_page(request.GET.get("page")),
            "categories": BlogCategory.objects.all(),
            "query": query,
        },
    )


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    BlogPost.objects.filter(pk=post.pk).update(views=post.views + 1)
    form = BlogCommentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.save()
        messages.success(request, "Your comment is waiting for approval.")
        return redirect(post.get_absolute_url())
    related = BlogPost.objects.filter(category=post.category, is_published=True).exclude(pk=post.pk)[:3]
    return render(request, "blog_detail.html", {"post": post, "form": form, "related_posts": related})


def services(request):
    return render(request, "services.html", {"services": Service.objects.all()})


def testimonials(request):
    return render(request, "testimonials.html", {"testimonials": Testimonial.objects.all()})


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        message = form.save(commit=False)
        message.ip_address = request.META.get("HTTP_X_FORWARDED_FOR", request.META.get("REMOTE_ADDR", "")).split(",")[0]
        message.save()
        if settings.CONTACT_RECIPIENT_EMAIL:
            send_mail(
                f"Portfolio contact: {message.subject}",
                message.message,
                message.email,
                [settings.CONTACT_RECIPIENT_EMAIL],
                fail_silently=True,
            )
        messages.success(request, "Thanks. Your message has been sent.")
        return redirect("contact")
    return render(request, "contact.html", {"form": form})


def resume(request):
    active_resume = Resume.objects.filter(is_active=True).order_by("-created_at").first()
    return render(request, "resume.html", {"resume": active_resume})


@require_POST
def newsletter_subscribe(request):
    form = NewsletterForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Please check your email to verify your subscription.")
    else:
        messages.info(request, "That email is already subscribed or invalid.")
    return redirect(request.META.get("HTTP_REFERER", "home"))


@staff_member_required
def dashboard(request):
    start = timezone.now() - timedelta(days=30)
    popular_projects = Project.objects.order_by("-views")[:5]
    monthly_visitors = VisitorEvent.objects.filter(created_at__gte=start).count()
    return render(
        request,
        "dashboard.html",
        {
            "total_visitors": VisitorEvent.objects.count(),
            "monthly_visitors": monthly_visitors,
            "contact_messages": ContactMessage.objects.count(),
            "blog_views": BlogPost.objects.aggregate(total=Sum("views"))["total"] or 0,
            "popular_projects": popular_projects,
        },
    )


def robots_txt(request):
    return render(request, "robots.txt", content_type="text/plain")


def custom_404(request, exception):
    return render(request, "404.html", status=404)




def github_repositories(request):
    try:
        response = requests.get(
            f"https://api.github.com/users/{settings.GITHUB_USERNAME}/repos",
            timeout=10
        )

        if response.status_code == 200:
            repos = sorted(
                response.json(),
                key=lambda x: x.get("stargazers_count", 0),
                reverse=True
            )[:6]

            return JsonResponse({"repositories": repos})

        return JsonResponse({"repositories": []})

    except Exception:
        return JsonResponse({"repositories": []})