from django.core.management.base import BaseCommand
from store.models import Author, Book
import datetime

class Command(BaseCommand):
    help = 'Наполняет базу данных тестовыми данными о книгах'

    def handle(self, *args, **kwargs):
        self.stdout.write('Начало наполнения базы данных...')
        
        # Создаем авторов
        authors_data = [
            {'name': 'Лев Толстой', 'email': 'tolstoy@example.com', 'bio': 'Великий русский писатель'},
            {'name': 'Фёдор Достоевский', 'email': 'dostoevsky@example.com', 'bio': 'Классик русской литературы'},
            {'name': 'Дж. Р. Р. Толкин', 'email': 'tolkien@example.com', 'bio': 'Английский писатель, создатель Средиземья'},
            {'name': 'Агата Кристи', 'email': 'christie@example.com', 'bio': 'Королева детектива'},
            {'name': 'Харуки Мураками', 'email': 'murakami@example.com', 'bio': 'Японский писатель'},
        ]
        
        authors = []
        for author_data in authors_data:
            author, created = Author.get_or_create(
                email=author_data['email'],
                defaults={
                    'name': author_data['name'],
                    'bio': author_data['bio']
                }
            )
            authors.append(author)
            if created:
                self.stdout.write(f'Создан автор: {author["name"]}')
            else:
                self.stdout.write(f'Автор уже существует: {author["name"]}')
        
        # Создаем книги
        books_data = [
            {
                'title': 'Война и мир',
                'author': authors[0],
                'price': 899.99,
                'isbn': '978-5-17-111364-4',
                'description': 'Роман-эпопея Льва Толстого о жизни русского общества в эпоху наполеоновских войн.',
                'published_date': datetime.datetime(1869, 1, 1),
                'tags': ['классика', 'роман', 'история'],
                'in_stock': True
            },
            {
                'title': 'Преступление и наказание',
                'author': authors[1],
                'price': 599.99,
                'isbn': '978-5-17-111365-1',
                'description': 'Психологический роман о студенте Раскольникове и его теории о «право имеющих».',
                'published_date': datetime.datetime(1866, 1, 1),
                'tags': ['классика', 'психология', 'детектив'],
                'in_stock': True
            },
            {
                'title': 'Властелин колец: Братство кольца',
                'author': authors[2],
                'price': 1299.99,
                'isbn': '978-5-17-111366-8',
                'description': 'Первая часть эпической трилогии о хоббите Фродо и его путешествии к Роковой горе.',
                'published_date': datetime.datetime(1954, 7, 29),
                'tags': ['фэнтези', 'приключения', 'эпос'],
                'in_stock': True
            },
            {
                'title': 'Убийство в Восточном экспрессе',
                'author': authors[3],
                'price': 499.99,
                'isbn': '978-5-17-111367-5',
                'description': 'Знаменитый детектив Эркюль Пуаро расследует убийство в застрявшем поезде.',
                'published_date': datetime.datetime(1934, 1, 1),
                'tags': ['детектив', 'триллер', 'классика'],
                'in_stock': False
            },
            {
                'title': 'Норвежский лес',
                'author': authors[4],
                'price': 799.99,
                'isbn': '978-5-17-111368-2',
                'description': 'Роман о любви, потере и взрослении в Японии 1960-х годов.',
                'published_date': datetime.datetime(1987, 9, 4),
                'tags': ['роман', 'современная литература', 'япония'],
                'in_stock': True
            },
            {
                'title': 'Анна Каренина',
                'author': authors[0],
                'price': 749.99,
                'isbn': '978-5-17-111369-9',
                'description': 'Трагическая история любви замужней женщины и молодого офицера.',
                'published_date': datetime.datetime(1877, 1, 1),
                'tags': ['классика', 'роман', 'любовь'],
                'in_stock': True
            },
            {
                'title': 'Братья Карамазовы',
                'author': authors[1],
                'price': 899.99,
                'isbn': '978-5-17-111370-5',
                'description': 'Последний и самый зрелый роман Достоевского о вере, сомнении и морали.',
                'published_date': datetime.datetime(1880, 1, 1),
                'tags': ['классика', 'философия', 'роман'],
                'in_stock': True
            },
        ]
        
        for book_data in books_data:
            book_data_with_author = book_data.copy()
            book_data_with_author['author_id'] = book_data['author']['_id']
            book_data_with_author['created_at'] = datetime.datetime.utcnow()
            
            existing_book = Book.collection.find_one({'isbn': book_data['isbn']})
            if not existing_book:
                Book.collection.insert_one(book_data_with_author)
                self.stdout.write(f'Создана книга: {book_data["title"]}')
            else:
                self.stdout.write(f'Книга уже существует: {book_data["title"]}')
        
        # Выводим статистику
        total_authors = Author.collection.count_documents({})
        total_books = Book.collection.count_documents({})
        
        self.stdout.write(self.style.SUCCESS(f'\nГотово!'))
        self.stdout.write(f'Всего авторов: {total_authors}')
        self.stdout.write(f'Всего книг: {total_books}')
