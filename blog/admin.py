from django.contrib import admin
from .models import Post, Comment, Profile, Like

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created', 'published')
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'author', 'created', 'active' )
    list_filter = ('active', 'created')
    actions = ['approve_comments']
    def approve_comments(self, request, queryset):
        queryset.update(active=True)
        # TODO: Вывод сообщений о успешной модерации нескольких комментариев одновременно
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user',)

admin.site.register(Like)
# 1801
from .models import Product, CartItem, Order
admin.site.register(Product)
admin.site.register(CartItem)
admin.site.register(Order)
from django.contrib import admin





from .models import Slide
@admin.register(Slide)
class SlideAdmin(admin.ModelAdmin):
    list_display = ('title','show_title', 'is_active', 'order', 'created_at')
    list_filter = ('is_active', 'created_at')
    list_editable = ('is_active', 'order','show_title')
    search_fields = ('title', 'description')
    fieldsets = (
        (None, {
            'fields': ('title', 'show_title', 'description', 'image' )
        }),
        ('Настройки', {
            'fields': ('link', 'is_active', 'order')
        }),
    )

# python manage.py makemigrations
# python manage.py migrate