from django.conf import settings

from .forms import NewsletterForm
from .models import Resume


def site_context(request):
    return {
        "site_url": settings.SITE_URL,
        "github_username": settings.GITHUB_USERNAME,
        "google_maps_embed_url": settings.GOOGLE_MAPS_EMBED_URL,
        "active_resume": Resume.objects.filter(is_active=True).order_by("-created_at").first(),
        "newsletter_form": NewsletterForm(),
    }
