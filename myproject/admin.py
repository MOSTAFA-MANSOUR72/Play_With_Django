from django.contrib import admin
from .models import Post, Category, Tag, Comment


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
	list_display = ('title', 'username', 'created_at', 'category')
	search_fields = ('title', 'username', 'content')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	list_display = ('name',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
	list_display = ('name',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
	list_display = ('author', 'post', 'created_at')
	search_fields = ('author', 'content')