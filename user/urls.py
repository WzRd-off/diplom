from django.urls import path
from .views import *
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.conf.urls.static import static
from django.conf import settings
from django.views.generic import RedirectView

"""
Для каждой функции нужен свой url для выполнения этой функции, а также имя которое позже будет использоваться в html
Поведение новых путей такое же, как и написанные тобой выше
В путь передайтся (если это нужно) какой-то аргумент, который будет отображаться в адрессной строке и этот же аргумент
будет для функции, которая выполняется при переходе на этот путь
"""

urlpatterns = [
    path('', userview, name='posts_list_url'),
    path('Start', startRaspoz, name='startRaspoz'),
    path('Configuration', configuration , name='configuration'),
    path('DownloadFile', downloadFile , name='Downloadfile'),
    path('modeldown', download_file , name='download_file'),
]

# Нужно для отображения в адрессной строке номрмального пути , где хранятся картинки и статические файлы
urlpatterns += staticfiles_urlpatterns() + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
