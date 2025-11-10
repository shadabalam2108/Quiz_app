# from django.db import models
# from django.contrib.auth.models import User

# class Student(models.Model):
#     st_user=models.CharField(max_length=40)
#     st_password=models.CharField(max_length=50)
      


# class Category(models.Model):
#     name=models.CharField(max_length=50)
#     description=models.CharField(max_length=255)

# class Question(models.Model):
#     Category=models.ForeignKey(Category,on_delete=models.CASCADE)
#     question_text=models.TextField()
#     option1=models.CharField(max_length=2)
#     option2=models.CharField(max_length=2)
#     option3=models.CharField(max_length=2)
#     option4=models.CharField(max_length=2)
#     correct_option=models.CharField()

# class Result(models.Model):
#     user=models.ForeignKey(User,on_delete=models.CASCADE)
#     question=models.ForeignKey(Question,on_delete=models.CASCADE)
#     score=models.IntegerField()
#     date=models.DateTimeField(auto_now=True)


# # Create your models here.
