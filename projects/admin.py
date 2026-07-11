from django.contrib import admin

from .models import Category, Donation, Project, Tag


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'category', 'target', 'start_date', 'end_date', 'is_active')
    list_filter = ('is_active', 'category', 'tags')
    search_fields = ('title', 'details')


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('project', 'donor', 'amount', 'anonymous', 'created_at')
    list_filter = ('anonymous', 'created_at')
    search_fields = ('project__title', 'donor__email')
