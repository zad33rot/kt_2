from django.shortcuts import get_object_or_404, render

from blog.models import Post, Category
from blogicum.constants import MAX_POSTS_ON_MAIN


def index(request):
    template = 'blog/index.html'
    post_list = Post.pub_posts.all()[:MAX_POSTS_ON_MAIN]
    context = {'post_list': post_list}
    return render(request, template, context)


def post_detail(request, post_id):
    post = get_object_or_404(Post.objects, pk=post_id)
    if post.author != request.user:
        post = get_object_or_404(Post.pub_posts, pk=post_id)
    context = {'post': post}
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    template = 'blog/category.html'
    category = get_object_or_404(
        Category.objects.filter(is_published=True),
        slug=category_slug
    )
    post_list = Post.pub_posts.filter(
        category=category
    )
    context = {'category': category, 'post_list': post_list}
    return render(request, template, context)
