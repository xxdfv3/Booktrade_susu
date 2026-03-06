from django_mongoengine import Document
from mongoengine import (
    StringField, DateTimeField, FloatField,
    ListField, ReferenceField, BooleanField
)
import datetime

class Author(Document):
    name = StringField(required=True, max_length=100)
    email = StringField(required=True, unique=True)
    bio = StringField(max_length=500)
    created_at = DateTimeField(default=datetime.datetime.utcnow)

    meta = {
        'collection': 'authors',
        'indexes': ['email', 'name'],
        'ordering': ['-created_at']
    }

    def __str__(self):
        return self.name

class Book(Document):
    title = StringField(required=True, max_length=200)
    isbn = StringField(unique=True, sparse=True)  # sparse=True — разрешает null, но уникален если есть
    author = ReferenceField(Author, required=True)
    description = StringField(max_length=1000)
    price = FloatField(required=True)
    published_date = DateTimeField()
    tags = ListField(StringField(max_length=50))
    in_stock = BooleanField(default=True)
    created_at = DateTimeField(default=datetime.datetime.utcnow)

    meta = {
        'collection': 'books',
        'indexes': ['title', 'isbn', 'tags', '-published_date'],
        'ordering': ['-published_date']
    }

    def __str__(self):
        return self.title
