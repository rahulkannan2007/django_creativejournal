
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Post
from .forms import PostForm


def post_list(request):
    posts = Post.objects.filter(is_published=True)

    return render(request, "posts/post_list.html", {
        "posts": posts
    })


def post_detail(request, pk):
    post = get_object_or_404(
        Post,
        pk=pk,
        is_published=True
    )

    return render(request, "posts/post_detail.html", {
        "post": post
    })


def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save()
            messages.success(
                request,
                "Your game has been uploaded successfully!"
            )
            return redirect("posts:detail", pk=post.pk)

    else:
        form = PostForm()

    return render(request, "posts/post_form.html", {
        "form": form
    })
