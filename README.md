# -TenantOS-Multi-Tenant-B2B-SaaS-Architecture

## About
Tenant OS is a multi-tenant B2B SaaS platform.
One application serves many companies (tenants),
and each company can only see its own data.

## Features
- Company (tenant) signup
- User login and roles (Admin, Member)
- Data isolation between companies
- Subscription plans (Free, Pro)
- Admin dashboard

## Architecture
- Multi-tenancy model: shared database with a tenant_id column
- Every table has a tenant_id
- Every request is filtered by tenant_id
## Tech stack
- Backend:Django(python)
- Database:SQLite(development),shared schema with tenant_id isolation

## Local setup
- Clone the repository and open the backend folder
- Install python dependencies and run Django migrations
- Start the development server with python manage.py runsever
