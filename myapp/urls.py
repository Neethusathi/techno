from django.urls import path
from myapp import views


urlpatterns = [
    path('dashboard/',views.dashboard,name="dashboard"),
    path('save_book/',views.save_book,name="save_book"),
    path('display_book/',views.display_book,name="display_book"),
    path('book_delete/<int:bi>',views.book_delete,name="book_delete"),
    path('edit_book/<int:bi>',views.edit_book,name="edit_book"),
    path('update_book/<int:si>',views.update_book,name="update_book"),
    path('user_login/',views.user_login,name="user_login"),
    path('signup/',views.signup,name="signup"),
    path('login/',views.login,name="login"),
    path('user_logout/',views.user_logout,name="user_logout"),
]

