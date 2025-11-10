from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .import views

urlpatterns = [
			path('',views.Home,name="Home"),
			path('Base/',views.Base,name="Base"),
			path('Admin_Login/',views.Admin_Login,name="Admin_Login"),
			path('User_Login/',views.User_Login,name="User_Login"),
			path('User_Registration/',views.User_Registration,name="User_Registration"),
			path('Logout/',views.Logout,name="Logout"),
			path('view_users/',views.view_users,name="view_users"),
			path('view_feedback/',views.view_feedback,name="view_feedback"),
			path('view_hospitals/',views.view_hospitals,name="view_hospitals"),
			path('give_feedback/',views.give_feedback,name="give_feedback"),
			path('prediction/',views.prediction,name="prediction"),
			path('chatbot/',views.chatbot,name="chatbot"),
			path('heart/',views.heart,name="heart"),
			path('liver/',views.liver,name="liver"),
			path('diabetes/',views.diabetes,name="diabetes"),
			path('hospitals/',views.hospitals,name="hospitals"),

			path('Logout/',views.Logout,name="Logout"),

]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)