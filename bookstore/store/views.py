from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from store.models import Book, Author
import datetime


def book_list(request):
    """Главная страница - список всех книг с пагинацией"""
    books = Book.get_all()
    
    # Пагинация: N элементов на странице
    page_size = request.GET.get('page_size', 5)  # По умолчанию 5 книг на странице
    try:
        page_size = int(page_size)
        if page_size < 1:
            page_size = 5
    except (ValueError, TypeError):
        page_size = 5
    
    paginator = Paginator(books, page_size)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'paginator': paginator,
        'page_size': page_size,
    }
    return render(request, 'store/book_list.html', context)


def book_create(request):
    """Добавление новой книги"""
    authors = Author.get_all()
    
    if request.method == 'POST':
        title = request.POST.get('title')
        author_id = request.POST.get('author')
        price = request.POST.get('price')
        isbn = request.POST.get('isbn')
        description = request.POST.get('description')
        published_date = request.POST.get('published_date')
        tags = request.POST.get('tags', '')
        in_stock = request.POST.get('in_stock') == 'on'
        
        # Получаем или создаем автора
        author = None
        if author_id:
            author = Author.get_by_id(author_id)
        else:
            # Создаем нового автора если указан email
            author_email = request.POST.get('author_email')
            author_name = request.POST.get('author_name')
            if author_email and author_name:
                author, _ = Author.get_or_create(
                    email=author_email,
                    defaults={'name': author_name}
                )
        
        if title and author and price:
            try:
                book_data = {
                    'title': title,
                    'author': author,
                    'author_id': author['_id'],
                    'price': float(price),
                    'isbn': isbn or None,
                    'description': description or '',
                    'published_date': datetime.datetime.strptime(published_date, '%Y-%m-%d') if published_date else None,
                    'tags': [t.strip() for t in tags.split(',') if t.strip()] if tags else [],
                    'in_stock': in_stock,
                    'created_at': datetime.datetime.utcnow()
                }
                Book.collection.insert_one(book_data)
                return redirect('book_list')
            except Exception as e:
                print(f"Error creating book: {e}")
    
    context = {
        'authors': authors,
        'action': 'create'
    }
    return render(request, 'store/book_form.html', context)


def book_edit(request, pk):
    """Редактирование книги"""
    book = Book.get_by_id(pk)
    authors = Author.get_all()
    
    if request.method == 'POST':
        title = request.POST.get('title')
        author_id = request.POST.get('author')
        price = request.POST.get('price')
        isbn = request.POST.get('isbn')
        description = request.POST.get('description')
        published_date = request.POST.get('published_date')
        tags = request.POST.get('tags', '')
        in_stock = request.POST.get('in_stock') == 'on'
        
        author = None
        if author_id:
            author = Author.get_by_id(author_id)
        else:
            author_email = request.POST.get('author_email')
            author_name = request.POST.get('author_name')
            if author_email and author_name:
                author, _ = Author.get_or_create(
                    email=author_email,
                    defaults={'name': author_name}
                )
            else:
                author = book['author']
        
        if title and author and price:
            try:
                update_data = {
                    'title': title,
                    'author': author,
                    'author_id': author['_id'],
                    'price': float(price),
                    'isbn': isbn or None,
                    'description': description or '',
                    'published_date': datetime.datetime.strptime(published_date, '%Y-%m-%d') if published_date else None,
                    'tags': [t.strip() for t in tags.split(',') if t.strip()] if tags else [],
                    'in_stock': in_stock
                }
                Book.collection.update_one({'_id': book['_id']}, {'$set': update_data})
                return redirect('book_list')
            except Exception as e:
                print(f"Error updating book: {e}")
    
    context = {
        'book': book,
        'authors': authors,
        'action': 'edit'
    }
    return render(request, 'store/book_form.html', context)


def book_delete(request, pk):
    """Удаление книги"""
    book = Book.get_by_id(pk)
    
    if request.method == 'POST':
        Book.collection.delete_one({'_id': book['_id']})
        return redirect('book_list')
    
    context = {'book': book}
    return render(request, 'store/book_confirm_delete.html', context)
