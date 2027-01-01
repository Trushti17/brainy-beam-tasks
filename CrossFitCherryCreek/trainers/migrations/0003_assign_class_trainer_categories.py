from django.db import migrations


def update_seeded_trainers(apps, schema_editor):
    Trainer = apps.get_model("trainers", "Trainer")
    Trainer.objects.filter(name="Rahul Patel").update(name="Rahul Sharma")
    Trainer.objects.filter(name="Mital Sharma").update(name="Mittal Sharma")
    Trainer.objects.filter(name="Neha Joshi").update(specialization="Weight Loss")


class Migration(migrations.Migration):
    dependencies = [
        ("trainers", "0002_seed_initial_trainers"),
    ]

    operations = [
        migrations.RunPython(update_seeded_trainers, migrations.RunPython.noop),
    ]