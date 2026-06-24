import requests
from django.conf import settings
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.cache import cache_page

from .models import BlogPost, Project


@cache_page(60 * 15)
def github_api(request):
    username = settings.GITHUB_USERNAME
    profile = requests.get(f"https://api.github.com/users/{username}", timeout=8).json()
    repos = requests.get(
        f"https://api.github.com/users/{username}/repos",
        params={"sort": "updated", "per_page": 6},
        timeout=8,
    ).json()
    return JsonResponse({"profile": profile, "repositories": repos})


def global_search_api(request):
    query = request.GET.get("q", "").strip()
    if not query:
        return JsonResponse({"projects": [], "posts": []})
    projects = Project.objects.filter(
        Q(title__icontains=query) | Q(summary__icontains=query) | Q(technologies__icontains=query)
    )[:8]
    posts = BlogPost.objects.filter(
        Q(title__icontains=query) | Q(excerpt__icontains=query) | Q(content__icontains=query),
        is_published=True,
    )[:8]
    return JsonResponse(
        {
            "projects": [{"title": item.title, "url": item.get_absolute_url()} for item in projects],
            "posts": [{"title": item.title, "url": item.get_absolute_url()} for item in posts],
        }
    )
