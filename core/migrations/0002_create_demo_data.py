from django.db import migrations


def create_demo(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Post = apps.get_model('core', 'Post')

    # Create demo user using manager to set password correctly
    demo = User.objects.filter(username='demo').first()
    if not demo:
        try:
            demo = User.objects.create_user('demo', 'demo@example.com', 'demo123')
        except Exception:
            # fallback to basic create if manager not available
            demo = User.objects.create(username='demo', email='demo@example.com')
            demo.password = 'demo123'
            demo.save()

    # Create a couple of posts
    Post.objects.get_or_create(author=demo, content='Welcome to Mini Social! This is a demo post.')
    Post.objects.get_or_create(author=demo, content='You can post text and images. Try creating a post now!')
    Post.objects.get_or_create(author=demo, content='Follow others and like posts to interact.')


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_demo),
    ]
