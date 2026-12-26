from django.shortcuts import get_object_or_404, redirect
from fbv.decorators import render_html, render_json

from .emails import send_comment_email
from .forms import CommentForm
from .models import Post


@render_html("blog/post_list.html")
def post_list(request):
    return {"posts": Post.objects.published().select_related("author")}


@render_json
def post_json(request):
    return Post.objects.published().values("id", "title", "published_date")


@render_html("blog/post_detail.html")
def post_detail(request, pk):
    post = get_object_or_404(Post.objects.published().select_related("author"), pk=pk)
    form = CommentForm(request.POST or None)

    if request.is_post and form.is_valid():
        form.instance.post = post
        comment = form.save()

        if post.author.email:
            # Sent after the response
            send_comment_email.schedule(post.title, comment.author, post.author.email)

        return redirect("post_detail", pk=pk)

    return {"post": post, "form": form}
