print("Hello, World!")
print("hello , brow")
print("This is a simple Python application.")
print("Welcome to the world of programming!")








# ctrl + p
# > create env
# pilih Venv
# pilih versi python 3.xx.xx
# tunggu loading instalasi
# akan muncul folder .venv

# pip install django


# buat project baru di django
# >>> django-admin startproject mysite
# loncat ke folder mysite: 
# >>> cd mysite
# jalankan project nya:
# >>> python manage.py runserver
# akses url di browser: http://127.0.0.1:8000/ 
# >> copas atau tekan ctrl + click kiri
# matikan local server: ctrl + c
# buat app blog
# >>> python manage.py startapp blog










# daftarkan app baru ke settings.py di folder webapp pada list INSTALLED_APPS

# petakan url route di settingan globals
# buka urls.py di folder webapp
#  path('game/', include(game.urls)),

# buat file urls.py di folder game
# hubungkan dengan view.NAMA_METHOD nya

# ke halaman game
# http://127.0.0.1:8000/game
# http://127.0.0.1:8000/game/moba
# ke halaman blog
# http://127.0.0.1:8000/blog

# memanggil file .html di view
# buat folder templates di dalam folder game 
# copas file-file .html nya ke folder templates

# cara menampilkan konten di view.py
# metode 1: sisipkan kode html di view
# metode 2: panggil file .html lewat render()
