import ipaddress
from django.http import JsonResponse
from .models import Tenant


class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/admin/"):
            request.tenant = None
            return self.get_response(request)

        slug = request.headers.get("X-Tenant-Slug")
        if not slug:
            host = request.get_host().split(":")[0].lower()
            is_ip = False
            try:
                ipaddress.ip_address(host)
                is_ip = True
            except ValueError:
                pass

            if not is_ip and host != "localhost":
                parts = host.split(".")
                if len(parts) > 2 and parts[0] not in ("www", "api"):
                    slug = parts[0]

        request.tenant = None
        if slug:
            tenant = Tenant.objects.filter(slug=slug, is_active=True).first()
            if tenant is None:
                return JsonResponse({"error": "Invalid or inactive tenant"}, status=404)
            request.tenant = tenant

        return self.get_response(request)