Flask Blog Project Documentation
Project Overview
This Flask Blog project demonstrates a real-world blog system with authentication, CRUD operations, comments, search, and role-based access.
It covers multiple Flask concepts like Blueprints, Models, Jinja2 templates, Flask-Login, WTForms, SQLAlchemy and DB migrations.

How to Setup & Run

1) Create virtual environment:
   python -m venv venv

2) Activate environment:
   Windows: venv\Scripts\activate
   Linux/Mac: source venv/bin/activate

3) Install dependencies:
   pip install -r requirements.txt

4) Initialize DB:
   flask db init
   flask db migrate -m "initial tables"
   flask db upgrade

5) Run app:
   flask run

App will run on: http://127.0.0.1:5000

APIs List (Total 11)
API Endpoint	Method	Description
/	GET	Home page showing paginated posts
/create	GET/POST	Create blog post
/edit/<id>	GET/POST	Edit a post
/delete/<id>	GET	Delete post
/search	GET	Search posts by title/content
/comment/<id>	POST	Add comment to post
/post/<id>	GET	Single post detail with comments
/register	GET/POST	User registration
/login	GET/POST	User login
/logout	GET	Logout user
/profile/<username>	GET	User profile page with posts
Database Models

User:
- id
- username
- email
- password_hash
- bio (optional)

Post:
- id
- title
- content
- created_at
- author_id

Comment:
- id
- content
- created_at
- user_id
- post_id

Main Features

✅ User Registration & Login
✅ Create / Edit / Delete Posts
✅ Comment on Posts
✅ Search Posts
✅ Profile Page
✅ Pagination
✅ Authentication Protected Routes
