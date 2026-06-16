from django import forms
from .models import Post, Comment


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'username', 'content', 'image', 'category', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'post-form-input form-control', 'placeholder': 'Enter post title'}),
            'username': forms.TextInput(attrs={'class': 'post-form-input form-control', 'placeholder': 'Author name'}),
            'content': forms.Textarea(attrs={'class': 'post-form-textarea form-control', 'rows': 6, 'placeholder': 'Write your post content here...'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'tags': forms.SelectMultiple(attrs={'class': 'form-select', 'size': 8}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['author', 'content']
        widgets = {
            'author': forms.TextInput(attrs={'class': 'comment-form-input form-control', 'placeholder': 'Your name'}),
            'content': forms.Textarea(attrs={'class': 'comment-form-textarea form-control', 'rows': 4, 'placeholder': 'Write a comment...'}),
        }
