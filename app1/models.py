from django.db import models
from django.forms import ModelForm,Textarea
class jadmin(models.Model):
    name=models.CharField(max_length=30)
    email=models.EmailField(max_length=30)
    phno=models.IntegerField()
    pas=models.CharField(max_length=30)
    rpas=models.CharField(max_length=30)
    img=models.ImageField(upload_to='imageupload',default='')
    def __str__(self):
        return self.name
class Meta:
    db_table='jadmin'
class university(models.Model):
    univname=models.CharField(max_length=30)
    address=models.CharField(max_length=30)
    def __str__(self):
        return self.univname
class Meta:
    db_table='university'
# Create your models here.
class company(models.Model):
    cname=models.CharField(max_length=30)
    email=models.EmailField(max_length=30)
    phno=models.IntegerField()
    address=models.CharField(max_length=30)
    pas=models.CharField(max_length=30)
    approve=models.CharField(max_length=30)
    def __str__(self):
        return self.cname
class Meta:
    db_table='company'
class job(models.Model):
    jbtitle=models.CharField(max_length=300)
    jbdescript=models.CharField(max_length=500)
    jbloc=models.CharField(max_length=300)
    sal=models.CharField(max_length=300)
    jbcritr=models.CharField(max_length=300)
    dept=models.CharField(max_length=300)
    skillreq=models.CharField(max_length=500)
    companyname=models.CharField(max_length=500,default="")
    def __str__(self):
        return self.jbtitle
class Meta:
    db_table='job'
class district(models.Model):
    statename=models.CharField(max_length=30,default="")
    districtname=models.CharField(max_length=30)
    def __str__(self):
        return self.districtname
class Meta:
    db_table='district'
class state(models.Model):
    statename=models.CharField(max_length=30)
    def __str__(self):
        return self.statename
class Meta:
    db_table='state'
class companyprofile(models.Model):
    name = models.CharField(max_length=300)
    address = models.CharField(max_length=500)
    website = models.CharField(max_length=300)
    mainoffice = models.CharField(max_length=300)
    branch = models.CharField(max_length=300)
    project = models.CharField(max_length=300)
    about = models.CharField(max_length=500,default="")
    def __str__(self):
        return self.name
class Meta:
    db_table = 'companyprofile'
class applyjob(models.Model):
    semail=models.EmailField(max_length=30)
    compname=models.CharField(max_length=30)
    jobtitle=models.CharField(max_length=30)
    cv=models.FileField(upload_to='imageupload',default='')
    approve=models.CharField(max_length=30,default='')
    def __str__(self):
        return self.semail  
class Meta:
     db_table='applyjob'
class college(models.Model):
    clgname=models.CharField(max_length=30)
    university=models.CharField(max_length=30)
    collegecode=models.CharField(max_length=30,default="")
    address=models.CharField(max_length=30)
    statename=models.CharField(max_length=30)
    districtname=models.CharField(max_length=30)
    pincode=models.IntegerField()
    phno=models.IntegerField()
    email=models.EmailField(max_length=30,default="")
    pas=models.CharField(max_length=30)
    approve=models.CharField(max_length=30)
    def __str__(self):
        return self.clgname
class Meta:
    db_table='college'
class student(models.Model):
    statename=models.CharField(max_length=30,default="")
    districtname=models.CharField(max_length=30,default="")
    stname=models.CharField(max_length=30,default="")
    faname=models.CharField(max_length=30,default="")
    moname=models.CharField(max_length=30,default="")
    address=models.CharField(max_length=30,default="")
    email=models.EmailField(max_length=30,default="")
    phno=models.IntegerField(default="")
    university=models.CharField(max_length=30,default="")
    clgname=models.CharField(max_length=30,default="")
    pas=models.CharField(max_length=30,default="")
    approve=models.CharField(max_length=30,default="")
    def _str_(self):
        return self.faname
class Meta:
   db_table='student'
class course(models.Model):
    coursename=models.CharField(max_length=30)
    def __str__(self):
        return self.coursename
class Meta:
    db_table='course'

class dept(models.Model):
    coursename=models.CharField(max_length=30,default="")
    deptname=models.CharField(max_length=30)
    def __str__(self):
        return self.deptname
class Meta:
    db_table='dept'