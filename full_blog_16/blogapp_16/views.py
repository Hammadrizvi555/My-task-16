from django.shortcuts import render
from .models import Post, Category

def index(request):
    # Get featured post (most recent published post)
    try:
        featured_post = Post.objects.filter(published=True).latest('created_at')
    except Post.DoesNotExist:
        featured_post = None
    
    # Get recent posts (excluding the featured one)
    recent_posts = Post.objects.filter(published=True).exclude(
        id=featured_post.id if featured_post else None
    )[:6]
    
    # Get all categories
    categories = Category.objects.all()
    
    context = {
        'featured_post': featured_post,
        'posts': recent_posts,
        'categories': categories,
    }
    
    return render(request, 'index.html', context)