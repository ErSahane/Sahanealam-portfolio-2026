from .models import VisitorEvent


class VisitorTrackingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.method == "GET" and not request.path.startswith(("/static/", "/media/", "/admin/jsi18n/")):
            ip_address = request.META.get("HTTP_X_FORWARDED_FOR", request.META.get("REMOTE_ADDR", "")).split(",")[0]
            VisitorEvent.objects.create(
                path=request.path[:255],
                ip_address=ip_address or None,
                user_agent=request.META.get("HTTP_USER_AGENT", "")[:1000],
            )
        return response
