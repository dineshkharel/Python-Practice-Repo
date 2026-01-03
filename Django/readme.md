# Django
Django is a high-level Python web framework that allows you to build web applications quickly and efficiently. It follows the MVT (Model-View-Template) architecture, which helps in organizing code in a clean and maintainable way.

## MVT (Model, view, Template) Structure
MVT stands for model,view template,which is the architecture Django uses to organize web applications
- Model(M) -> Handles data and database logic
- View(V) -> Handles bussiness logic and connects model and template(Actually acts like controller)
- Template (T) -> Handles presentation(User interface)
---

# How MVT works
- User sends a request in the browser
- URL dispatcher(urls.py) route the request to the correct View.
- View interacts with the model if needed
- View passes the data to the Template
- Template renders HTML and sends back it to the user


![alt text](Images_for_readme/MVT.png)

---
# How to install Django
Install the Django in your virtual environment using the command 
```bash
uv pip install django 
```
Demo: 

![alt text](Images_for_readme/image.png)

# Django Commands
## Startproject Command
This command is used to crerate a new Django Project
``` bash 
django-admin startproject Project_name
```
Demo : 

![alt text](Images_for_readme/image-1.png)

This creates a folder structure like ths: 

![alt text](Images_for_readme/image-2.png)


## File description:

- ### settings.py:
It is the main configuration file of your project.It contains Database settings, installed apps, middleware, templates, static files, secret key,etc


- ### urls.py:
It is the URL manager.

It tells Django: 

```"When a user vists this url, call this view"```



- ###  _init_.py:
An empty file that tell python:

``` Treat this folder as a python package"```

- ### wsgi.py:

wsgi = web server gateway interface

Helps deploy your django project to production servers like Apache or Nginx

- ### asgi.py:
 asgi = Asynchronous Server Gateway Interface
 
Supports modern features like: webSockets, realtime updates, Async requests


- ### manage.py: 
It is basically the remote control of your django project.
1. Runs the development server

2. Applies database migrations

3. Create users

4. Runs administrative commands

- manage.py commands: 
 ``` nginx
 python manage.py runserver
```
Starts the Django website locally

``` nginx
python manage.py startapp app_name
```
This command create a new app inside your project

```nginx
python manage.py migrate
```
This command updates your database whenever changes happen in django

``` nginx
python manage.py makemigrations
```
Django looks at ytour model and make migration files

``` nginx
python manage.py help
```
It shows the list of available Django commands that can run using manage.py 
