from django.db import migrations


def create_initial_trainers(apps, schema_editor):
    Trainer = apps.get_model("trainers", "Trainer")
    trainers = [
        ("Rahul Patel", "CrossFit Training"),
        ("Mital Sharma", "Yoga & Fitness"),
        ("Sita Rathod", "Strength Training"),
        ("Arjun Mehta", "Weight Loss"),
        ("Priya Desai", "CrossFit Training"),
        ("Karan Shah", "Strength Training"),
        ("Neha Joshi", "Yoga & Fitness"),
    ]

    for name, specialization in trainers:
        Trainer.objects.get_or_create(
            name=name,
            defaults={"specialization": specialization},
        )


class Migration(migrations.Migration):
    dependencies = [
        ("trainers", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_initial_trainers, migrations.RunPython.noop),
    ]
