from django.contrib.sitemaps.views import sitemap
from django.urls import path

from . import api, views
from .sitemaps import BlogSitemap, ProjectSitemap, StaticViewSitemap
from portfolio.views import github_repositories

sitemaps = {"static": StaticViewSitemap, "projects": ProjectSitemap, "blog": BlogSitemap}

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("projects/", views.projects, name="projects"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),
    path("blog/", views.blog, name="blog"),
    path("blog/<slug:slug>/", views.blog_detail, name="blog_detail"),
    path("services/", views.services, name="services"),
    path("testimonials/", views.testimonials, name="testimonials"),
    path("contact/", views.contact, name="contact"),
    path("resume/", views.resume, name="resume"),
    path("newsletter/", views.newsletter_subscribe, name="newsletter_subscribe"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("api/github/", api.github_api, name="github_api"),
    path("api/search/", api.global_search_api, name="global_search_api"),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("robots.txt", views.robots_txt, name="robots_txt"),
    path("api/github/", github_repositories, name="github_repositories"),
]
