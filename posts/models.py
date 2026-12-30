
from django.db import models
from django.core.validators import FileExtensionValidator
from django.urls import reverse


class Post(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(
        upload_to="game_images/",
        blank=True,
        null=True
    )
    game_file = models.FileField(
        upload_to="games/",
        validators=[FileExtensionValidator(["zip"])]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("posts:detail", kwargs={"pk": self.pk})

    class Meta:
        ordering = ["-created_at"]
