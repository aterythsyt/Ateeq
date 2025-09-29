from django.contrib import admin

from .models import BlogPost, ChatMessage, Inquiry, PortfolioProject, Service, TeamMember


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'short_description')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(PortfolioProject)
class PortfolioProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'client_name', 'service', 'delivered_on', 'is_featured')
    list_filter = ('is_featured', 'service')
    search_fields = ('title', 'client_name', 'description')
    prepopulated_fields = {'slug': ('title',)}
    autocomplete_fields = ('service',)


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'updated_at')
    search_fields = ('name', 'role')


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at', 'is_published')
    list_filter = ('is_published',)
    search_fields = ('title', 'excerpt', 'content')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('-published_at',)


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'created_at', 'is_resolved')
    list_filter = ('is_resolved', 'created_at')
    search_fields = ('subject', 'name', 'email', 'message')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('session_key', 'name', 'is_admin', 'is_read', 'created_at')
    list_filter = ('is_admin', 'is_read', 'created_at')
    search_fields = ('session_key', 'name', 'email', 'message')
    readonly_fields = ('created_at', 'updated_at')
