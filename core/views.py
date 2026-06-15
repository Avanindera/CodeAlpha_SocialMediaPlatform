from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth import login
from django.contrib.auth.models import User
from .models import Post, Comment, Like, Follow
from .forms import PostForm, CommentForm, SignUpForm
from django.views.decorators.http import require_POST


def index(request):
    posts = Post.objects.order_by('-created_at').all()
    post_form = PostForm()
    return render(request, 'index.html', {'posts': posts, 'post_form': post_form})


def post_detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    comment_form = CommentForm()
    is_liked = False
    if request.user.is_authenticated:
        is_liked = Like.objects.filter(user=request.user, post=post).exists()
    return render(request, 'post_detail.html', {'post': post, 'comment_form': comment_form, 'is_liked': is_liked})


def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    posts = user.posts.order_by('-created_at')
    is_following = False
    if request.user.is_authenticated:
        is_following = Follow.objects.filter(follower=request.user, following=user).exists()
    return render(request, 'profile.html', {'profile_user': user, 'posts': posts, 'is_following': is_following})


@login_required
@require_POST
def create_post(request):
    form = PostForm(request.POST)
    if form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
    return redirect('index')


@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()
    return redirect('post_detail', post_id=post_id)


@login_required
@require_POST
def toggle_like(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
        liked = False
    else:
        liked = True
    return JsonResponse({'liked': liked, 'likes_count': post.likes.count()})


@login_required
@require_POST
def toggle_follow(request, username):
    target = get_object_or_404(User, username=username)
    if target == request.user:
        return JsonResponse({'error': 'cannot follow yourself'}, status=400)
    rel, created = Follow.objects.get_or_create(follower=request.user, following=target)
    if not created:
        rel.delete()
        following = False
    else:
        following = True
    return JsonResponse({'following': following, 'followers_count': target.followers.count()})


def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})
