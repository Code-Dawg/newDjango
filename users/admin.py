from django.contrib import admin
from .models import CustomUser,UserProfile

# Register your models here.
from .models import CustomUser
@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display=['email','username','full_name','is_staff']
    list_filter=['is_staff','is_active']
    search_fields=['email','username','full_name']
    ordering=['email']
    fieldsets=(
        (None,{'fields':('email','username','full_name','password')}),
        ('Permissions',{'fields':('is_staff','is_active')}),
        )
    @admin.register(UserProfile)
    class UserProfileAdmin(admin.ModelAdmin):
        list_display=['user','bio']
        search_fields=['user__email','user__username','bio'] 