from django.urls import path, include
from . import views
#подключение стандартных функций для входа/выхода
from django.contrib.auth import views as auth_views
app_name = 'blog'
#app_name=blog , 
# чтобы в HTML ссылаться на пути как blog:post_list
urlpatterns = [
    #главная страница, где посты блога будут отображаться
    #в файле views.py будет функция post_list
    path('', views.post_list, name='post_list'),
    path('post/create_post/', views.create_post, name='create_post'),
    #страница конкретного поста (детальная)
path('post/<slug:slug>/', views.post_detail, name='post_detail'),
#для обработки лайков через AJAX
path('post/<slug:slug>/like/', views.like_post, name='like_post'),
#стандартные настройки для страницы входа, выхода и смены пароля
path('accounts', include('django.contrib.auth.urls')),
#django.contrib.auth.urls - набор стандартный путей от модуля django
path('register/', views.register, name='register'),
path('comment/<int:pk>/delete/', views.delete_comment, name="delete_comment"),
path('comment/<int:pk>/like/', views.like_comment, name="like_comment"),
path('profile/edit/', views.edit_profile, name="edit_profile"),
path('dashboard/', views.dashboard, name="dashboard"),
path('password-change/',
     auth_views.PasswordChangeView.as_view(
         template_name='blog/password_change.html',
         success_url='/dashboard/'
     ),
     name='password_change'),

    #  новое, путь к каталогу услуг
    path('services/', views.service_list, name='service_list'),

# новое, путь к конкретной услуге по ее АЙДИ (индивидуальному номеру из базы)
path('services/<int:product_id>/', views.service_detail, name='service_detail'),




# новое, путь к корзине, куда мы добавляем услугу
path('cart/', views.cart, name='cart'),






path('order/create/', views.create_order, name='create_order'),

]

from django.conf import settings
from django.conf.urls.static import static
from django.views.decorators.csrf import csrf_exempt
from ckeditor_uploader import views as ck_views

upload = csrf_exempt(ck_views.upload)
urlpatterns += [
    path('ckeditor/', include('ckeditor_uploader.urls')),
    path('ckeditor/upload/', upload, name='ckeditor_upload'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


