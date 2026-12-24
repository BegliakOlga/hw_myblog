import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hw_myblog.settings')
django.setup()

from django_seed import Seed
from faker import Faker
from blog.models import Post


def generate_posts(count=10):
    seeder = Seed.seeder()
    seeder.faker = Faker('ru_RU')  # напрямую заменяем внутренний faker сидера на русский

    seeder.add_entity(Post, count, {
        'title': lambda x: seeder.faker.sentence(nb_words=5).rstrip('.'),
        'content': lambda x: seeder.faker.text(max_nb_chars=600),
    })

    seeder.execute()
    print(f'Успешно создано {count} постов на русском языке через django-seed!')


if __name__ == '__main__':
    generate_posts(10)