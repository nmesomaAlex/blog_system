from django.urls import path

from post.views import CreatePostView, CommentView, DeletePostView, LikePostView, ListPostView

urlpatterns = [
    path('',CreatePostView.as_view(),name='create-post'),
    path('<int:post_id>/comment/', CommentView.as_view()),
    path('<int:post_id>/like/', LikePostView.as_view()),
    path('<int:post_id>/delete/', DeletePostView.as_view()),
    path('list/', ListPostView.as_view(), name='list-post'),
]