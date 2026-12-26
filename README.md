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
- Backend:Djanjo(python)
- Database:SQLite(development),shared schema with tenant_id isolation