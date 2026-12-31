# """
# URL configuration for config project.

# The `urlpatterns` list routes URLs to views. For more information please see:
#     https://docs.djangoproject.com/en/6.1/topics/http/urls/
# Examples:
# Function views
#     1. Add an import:  from my_app import views
#     2. Add a URL to urlpatterns:  path('', views.home, name='home')
# Class-based views
#     1. Add an import:  from other_app.views import Home
#     2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
# Including another URLconf
#     1. Import the include() function: from django.urls import include, path
#     2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
# """
# from django.contrib import admin
# from django.urls import path
# from django.http import HttpResponse
# from tenants import views as tenant_views
# def home(request):
#     return HttpResponse("""<h1>Welcome to TenantOS</h1>
#     <h2> Multi-Tenant B2B SaaS Architecture</h2>
#     <p>TenantOS server is working succcessfull!</p>""")

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     # path("", home, name="home"),
#     path("api/tenants/", tenant_views.create_tenant),
#     path("api/tenants/current/", tenant_views.current_tenant),
# ]
from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from tenants.views import create_tenant

def home(request):
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>TenantOS | Multi-Tenant B2B SaaS</title>
        <style>
            * {
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }
            body {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
                background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
                height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                color: #1f2937;
            }
            .card {
                background: #ffffff;
                padding: 3rem 3.5rem;
                border-radius: 16px;
                box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
                text-align: center;
                max-width: 520px;
                width: 90%;
            }
            .badge {
                display: inline-flex;
                align-items: center;
                gap: 8px;
                background-color: #ecfdf5;
                color: #059669;
                font-size: 0.875rem;
                font-weight: 600;
                padding: 6px 14px;
                border-radius: 9999px;
                margin-bottom: 1.5rem;
                border: 1px solid #a7f3d0;
            }
            .dot {
                height: 8px;
                width: 8px;
                background-color: #10b981;
                border-radius: 50%;
            }
            h1 {
                font-size: 2.25rem;
                font-weight: 800;
                color: #111827;
                margin-bottom: 0.5rem;
                letter-spacing: -0.025em;
            }
            h3 {
                font-size: 1.125rem;
                font-weight: 500;
                color: #4b5563;
                margin-bottom: 1.5rem;
            }
            p {
                font-size: 0.95rem;
                color: #6b7280;
                line-height: 1.5;
                margin-bottom: 2rem;
            }
            .btn {
                display: inline-block;
                background-color: #2563eb;
                color: #ffffff;
                text-decoration: none;
                font-weight: 600;
                padding: 12px 28px;
                border-radius: 8px;
                transition: background-color 0.2s ease;
            }
            .btn:hover {
                background-color: #1d4ed8;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <div class="badge">
                <span class="dot"></span>
                TenantOS Server Running
            </div>
            <h1>Welcome to TenantOS</h1>
            <h3>Multi-Tenant B2B SaaS Architecture</h3>
            <p>Your core environment is active and ready. Manage workspaces, configure tenant routing, or access the administration panel below.</p>
            <a href="/admin/" class="btn">Open Admin Panel</a>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html_content)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('api/tenants/', create_tenant),]