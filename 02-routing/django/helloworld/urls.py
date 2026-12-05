from django.urls import re_path
from samples import features, sections

from .views import welcome

# Uncomment the next two lines to enable the admin:
# from django.contrib import admin
# admin.autodiscover()


handler404 = "helloworld.views.error404"


urlpatterns = [
    re_path(f"^{s}/{f}$", welcome) for s in sections for f in features
]

urlpatterns += [re_path(rf"^(?P<locale>en|ru)/{f}$", welcome) for f in features]

urlpatterns += [
    re_path(rf"^(?P<user>\w+)/(?P<repo>\w+)/{f}$", welcome) for f in features
]
