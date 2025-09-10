from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from blog.views import signup, login, post_list, post_detail, comment_list, comment_detail, logout_view
from django.http import JsonResponse


def test_api(request):
    return JsonResponse({"message": "API is working!", "status": "success"})


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('login/', TemplateView.as_view(template_name='login.html'), name='login'),
    path('signup/', TemplateView.as_view(template_name='signup.html'), name='signup'),

    # API endpoints
    path('api/test/', test_api, name='api-test'),
    path('api/signup/', signup, name='api-signup'),
    path('api/login/', login, name='api-login'),
    path('api/logout/', logout_view, name='api-logout'),  
    path('api/posts/', post_list, name='api-post-list'),
    path('api/posts/<int:pk>/', post_detail, name='api-post-detail'),
    path('api/posts/<int:post_id>/comments/',
         comment_list, name='api-comment-list'),
    path('api/comments/<int:pk>/', comment_detail, name='api-comment-detail'),
]
