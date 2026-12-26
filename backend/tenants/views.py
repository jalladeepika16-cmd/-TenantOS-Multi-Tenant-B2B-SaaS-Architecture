from django.shortcuts import render

# Create your views here.
import json
from django.http import JsonResponse
from django.utils.text import slugify
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Tenant


@require_http_methods(["GET"])
def current_tenant(request):
    tenant = getattr(request, "tenant", None)
    if not tenant:
        return JsonResponse({"tenant": None, "detail": "Pass X-Tenant-Slug header"})
    return JsonResponse(
        {
            "id": str(tenant.id),
            "name": tenant.name,
            "slug": tenant.slug,
            "plan": tenant.plan,
        }
    )


@csrf_exempt
@require_http_methods(["POST"])
def create_tenant(request):
    try:
        payload = json.loads(request.body or "{}")
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    name = (payload.get("name") or "").strip()
    if not name:
        return JsonResponse({"error": "name is required"}, status=400)

    slug = slugify(payload.get("slug") or name)
    if Tenant.objects.filter(slug=slug).exists():
        return JsonResponse({"error": "slug already exists"}, status=409)

    plan = payload.get("plan", Tenant.Plan.FREE)
    valid_plans = {choice for choice, _ in Tenant.Plan.choices}
    if plan not in valid_plans:
        return JsonResponse({"error": "invalid plan"}, status=400)

    tenant = Tenant.objects.create(name=name, slug=slug, plan=plan)
    return JsonResponse(
        {
            "id": str(tenant.id),
            "name": tenant.name,
            "slug": tenant.slug,
            "plan": tenant.plan,
        },
        status=201,
    )