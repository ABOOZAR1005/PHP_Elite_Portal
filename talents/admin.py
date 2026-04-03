from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    # This shows all the "Challenge Task" details in one view
    list_display = ('user', 'role', 'test_score', 'payment_done', 'is_verified')
    list_filter = ('role', 'is_verified', 'payment_done')
    search_fields = ('user__username', 'full_name', 'location', 'framework')