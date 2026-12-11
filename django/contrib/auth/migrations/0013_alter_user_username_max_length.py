import django.contrib.auth.validators
from django.db import migrations, models


def shorten_usernames(apps, schema_editor):
    # Existing rows longer than the new limit would make the AlterField fail on
    # databases that enforce VARCHAR length, so trim them first.
    User = apps.get_model("auth", "User")
    for user in User.objects.filter(username__regex=r"^.{65,}$"):
        user.username = user.username[:64]
        user.save(update_fields=["username"])


class Migration(migrations.Migration):
    dependencies = [
        ("auth", "0012_alter_user_first_name_max_length"),
    ]

    operations = [
        migrations.RunPython(shorten_usernames, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="user",
            name="username",
            field=models.CharField(
                error_messages={"unique": "A user with that username already exists."},
                help_text="Required. 64 characters or fewer. Letters, digits and @/./+/-/_ only.",
                max_length=64,
                unique=True,
                validators=[django.contrib.auth.validators.UnicodeUsernameValidator()],
                verbose_name="username",
            ),
        ),
    ]
