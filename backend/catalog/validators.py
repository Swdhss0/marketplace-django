from pathlib import Path

from rest_framework import serializers

MAX_SIZE = 200 * 1024 * 1024


def check(upload, extensions):
    if Path(upload.name).suffix.lower() not in extensions:
        raise serializers.ValidationError(f"使用できる形式: {', '.join(extensions)}")
    if upload.size > MAX_SIZE:
        raise serializers.ValidationError("200MB以下にしてください。")
    return upload


def thumbnail_file(upload):
    return check(upload, [".jpg", ".jpeg", ".png", ".webp"])


def product_file(upload):
    return check(upload, [".jpg", ".jpeg", ".png", ".webp", ".mp4", ".pdf"])
