from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.http import HttpResponse 
from .models import ShortURL
from core.models import Tenant

class HomeView(View):
    def get(self, request):
        tenant = request.tenant
        context = {
            'tenant': tenant
        }
        return render(request, 'index.html', context)

    def post(self, request):
        original_url = request.POST.get('original_url')
        tenant = request.tenant
        
        if not original_url:
            return render(request, 'index.html', {'tenant': tenant, 'error': 'Please provide a URL'})
            
        # Create Short URL
        short_url, created = ShortURL.objects.get_or_create(
            original_url=original_url,
            tenant=tenant
        )
        
        full_short_url = request.build_absolute_uri('/') + short_url.short_code
        
        context = {
            'tenant': tenant,
            'short_url': full_short_url,
            'original_url': original_url
        }
        return render(request, 'index.html', context)

class RedirectView(View):
    def get(self, request, short_code):
        # Enforce tenant check if desired, or allow global lookup?
        # User requested: "1 BE, for multiple FE... largely same URL shorter app"
        # Usually checking tenant is safer to avoid collisions if we weren't generated unique codes globally.
        # But our generation is global-ish (checking ShortURL.objects.filter).
        # Let's simple check tenant as well to be strict.
        
        tenant = request.tenant
        short_url = get_object_or_404(ShortURL, short_code=short_code, tenant=tenant)
        
        return redirect(short_url.original_url)
