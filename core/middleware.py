from .models import Tenant
from django.http import Http404

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host()
        # Remove port number if present, though for local dev we might need to exact match including port
        # ideally we match exactly what is in the Tenant domain field.
        
        try:
            request.tenant = Tenant.objects.get(domain=host)
        except Tenant.DoesNotExist:
            # Fallback or 404. For now, let's try to get a default or 404
            # Useful for local dev if they access via 127.0.0.1:8000
            try:
                request.tenant = Tenant.objects.first()
                if not request.tenant:
                     # This will likely only happen on first run before any tenants exist
                     pass 
            except:
                pass
            
            # If we really want to enforce tenancy, we should 404 here if no tenant found
            # But for initial setup/admin access, we might need a bypass or default.
            # Let's leave request.tenant as None if not found, and handle in views.
            if not hasattr(request, 'tenant'):
                 request.tenant = None

        response = self.get_response(request)
        return response
