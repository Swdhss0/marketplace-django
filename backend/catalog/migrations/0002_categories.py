from django.db import migrations


def seed(apps, schema_editor):
    Category = apps.get_model("catalog", "Category")
    for slug, name in [("image", "画像"), ("video", "動画"), ("pdf", "PDF")]:
        Category.objects.get_or_create(slug=slug, defaults={"name": name})


class Migration(migrations.Migration):
    dependencies = [("catalog", "0001_initial")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
