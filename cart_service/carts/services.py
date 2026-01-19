import requests

# Địa chỉ của Book Service (đang chạy port 8002)
BOOK_SERVICE_URL = "http://127.0.0.1:8002/books/"

def get_book_info(book_id):
    try:
        response = requests.get(f"{BOOK_SERVICE_URL}{book_id}/")
        if response.status_code == 200:
            return response.json()
    except:
        return None
    return None
def search_books(query):
    try:
        response = requests.get(f"{BOOK_SERVICE_URL}search/", params={'q': query})
        if response.status_code == 200:
            return response.json()
    except:
        return None
    return None
def list_books():
    try:
        response = requests.get(f"{BOOK_SERVICE_URL}list/")
        if response.status_code == 200:
            return response.json()
    except:
        return None
    return None
def add_book(book_data):
    try:
        response = requests.post(f"{BOOK_SERVICE_URL}add/", json=book_data)
        if response.status_code == 201:
            return response.json()
    except:
        return None
    return None
def edit_book(book_id, book_data):
    try:
        response = requests.put(f"{BOOK_SERVICE_URL}edit/{book_id}/", json=book_data)
        if response.status_code == 200:
            return response.json()
    except:
        return None
    return None
def delete_book(book_id):
    try:
        response = requests.delete(f"{BOOK_SERVICE_URL}delete/{book_id}/")
        if response.status_code == 204:
            return True
    except:
        return False
    return False
