from django.urls import path, include
from rest_framework import routers

from movies import views

router = routers.DefaultRouter()

router.register("movies", views.MovieViewSet)
router.register("age-ratings", views.AgeRatingViewSet)

app_name = "movies"

urlpatterns = [
    path("", include(router.urls)),
]
