from flask import (
    Flask, request, render_template,
    make_response, abort, session
)
from datetime import datetime
from markupsafe import escape
from db import db
from models.book import Book

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
app.secret_key = b'a6a551258267b022a85fd8d369c882fdf0d7e4aa31a808cf2758eb12265f713f'
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/hello', methods= ['GET'])
@app.route('/hello/<username>/<int:year>', methods= ['GET'])
def hello_word(username= 'Hello World!', year= 2019):
    return f'Hello {username}, your {datetime.now().year - year} y. o.'

@app.route('/hello2', methods= ['GET'])
def hello_world2():
    username = request.args.get('username')
    year = request.args.get('year')

    return f'Hello {escape(username)}! Your {datetime.now().year - int(year)} y. o.'

@app.route('/hello3', methods= ['POST'])
def hello_world3():
    username = request.form.get('username')
    year = request.form.get('year')

    return f'Hello {escape(username)}! Your {datetime.now().year - int(year)} y. o.'

@app.route('/hello4/')
@app.route('/hello4/<name>')
def hello_world4(name= None):
    if name:
        session['username'] = name

    elif session.get('username'):
        name = session['username']

    temp = render_template('hello.html', person= name)
    resp = make_response(temp)
    if name:
        resp.set_cookie('author', name)

    return resp

@app.route('/login')
def login():
    abort(404)

@app.post('/books')
def book_create():
    book = Book(title= 'A', author= 'Author1', price= '10.3')
    db.session.add(book)
    db.session.commit()

    return f'{{"id": {book.id}, "title": "{book.title}", "author": "{book.author}", "price": {book.price}}}', 201

@app.get('/books/<int:pk>')
def book_get(pk):
    book = db.get_or_404(Book, pk)

    return f'{{"id": {book.id}, "title": "{book.title}", "author": "{book.author}", "price": {book.price}}}', 200

@app.get('/books')
def book_list():
    books = db.session.execute(db.select(Book).order_by(Book.id)).scalars()

    return f'{{"books": {books}}}'
