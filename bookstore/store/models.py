from pymongo import MongoClient
from bson.objectid import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
MONGODB_DB = os.getenv('MONGODB_DB', 'bookstore_db')

client = MongoClient(MONGODB_URI)
db = client[MONGODB_DB]


class Author:
    """Модель автора для работы с MongoDB"""
    collection = db['authors']
    
    @classmethod
    def get_all(cls):
        return list(cls.collection.find().sort('created_at', -1))
    
    @classmethod
    def get_by_id(cls, id):
        from bson.objectid import ObjectId
        return cls.collection.find_one({'_id': ObjectId(id)})
    
    @classmethod
    def get_or_create(cls, email, defaults=None):
        author = cls.collection.find_one({'email': email})
        created = False
        if not author:
            import datetime
            author_data = {'email': email, **defaults}
            author_data['created_at'] = datetime.datetime.utcnow()
            result = cls.collection.insert_one(author_data)
            author = cls.collection.find_one({'_id': result.inserted_id})
            created = True
        return author, created


class Book:
    """Модель книги для работы с MongoDB"""
    collection = db['books']
    
    @classmethod
    def get_all(cls):
        return list(cls.collection.find().sort('created_at', -1))
    
    @classmethod
    def get_by_id(cls, id):
        from bson.objectid import ObjectId
        return cls.collection.find_one({'_id': ObjectId(id)})
    
    @classmethod
    def get_or_create(cls, isbn, defaults=None):
        book = cls.collection.find_one({'isbn': isbn})
        created = False
        if not book:
            import datetime
            book_data = {'isbn': isbn, **defaults}
            book_data['created_at'] = datetime.datetime.utcnow()
            result = cls.collection.insert_one(book_data)
            book = cls.collection.find_one({'_id': result.inserted_id})
            created = True
        return book, created
    
    @classmethod
    def count(cls):
        return cls.collection.count_documents({})


# Для совместимости с Django views
class MongoModel:
    pass
