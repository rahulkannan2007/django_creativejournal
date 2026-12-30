
from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = [
            "title",
            "description",
            "image",
            "game_file",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your game name"
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Describe your game...",
                "rows": 5
            }),
        }

    def clean_game_file(self):
        file = self.cleaned_data.get("game_file")

        if file and file.size > 50 * 1024 * 1024:
            raise forms.ValidationError(
                "Game file must be smaller than 50 MB."
            )

        return file

    def clean_image(self):
        image = self.cleaned_data.get("image")

        if image and image.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                "Image must be smaller than 5 MB."
            )

        return image
