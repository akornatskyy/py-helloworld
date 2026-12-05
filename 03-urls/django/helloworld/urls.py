from django.urls import re_path
from samples import features, sections

from .views import repo_view, user_view, welcome

# Uncomment the next two lines to enable the admin:
# from django.contrib import admin
# admin.autodiscover()

urlpatterns = [
    re_path(r"^welcome$", welcome),
    re_path(r"^(?P<user>\w+)$", user_view),
    re_path(r"^(?P<user>\w+)/(?P<repo>\w+)$", repo_view, name="repo"),
]

urlpatterns += [
    re_path(f"^{s}/{f}$", welcome, name=f"{s}-{f}")
    for s in sections
    for f in features
]

urlpatterns += [
    re_path(rf"^(?P<user>\w+)/(?P<repo>\w+)/{f}$", welcome, name=f)
    for f in features
]
