from django.shortcuts import HttpResponse
from django.shortcuts import render,redirect
from .models import jadmin,university,company,job,district,state,companyprofile,applyjob,college,course,dept,student
from .forms import jadminform
from django.contrib import messages 

# Create your views here.
def index(request):
    return render(request, 'index.html')
def getadmindetails(request):
    ae=request.session['aemail']
    adm=jadmin.objects.filter(email=ae)
    for i in adm:
        name=i.name
        img=i.img
    return name,img
def getcompanydetails(request):
    cmpe=request.session['cemail']
    com=company.objects.filter(email=cmpe)
    for i in com:
        cname=i.cname
    return cname
def getstudentdetails(request):
    st=request.session['semail']
    std=student.objects.filter(email=st)
    for i in std:
        stname=i.stname
    return stname
def getcollegedetails(request):
    cl=request.session['coemail']
    clg=college.objects.filter(email=cl)
    for i in clg:
        clgname=i.clgname
    return clgname
def addadmin(request):
    if request.session.has_key('aemail'):    
        a=jadmin.objects.all()
        #get details of admin
        aname,aimg=getadmindetails(request)

        if request.method=='POST':
            form=jadminform(request.POST,request.FILES)
            if form.is_valid():
                try:
                    form.save()
                    return redirect('/addadmin')
                except:
                    pass
        else:
            form=jadminform()
        return render(request,'addadmin.html',{'form':form,'add':a,'aname':aname,'aimg':aimg})
    else:
         messages.success(request, "please login" )
         return redirect('/adminlogin')
def edit(request,id):
    a=jadmin.objects.get(id=id)
    aname,aimg=getadmindetails(request)
    if request.method=='POST':
        form=jadminform(request.POST,request.FILES,instance=a)
        if form.is_valid():
            try:
                form.save()
                return redirect('/addadmin')
            except:
                pass
    else:
        form=jadminform(instance=a)
    return render(request,'edit.html',{'form':form,'id':id,'aname':aname,'aimg':aimg})
def delete(request,id):
    a=jadmin.objects.get(id=id)
    a.delete()
    return redirect('/addadmin')
def adminlogin(request):
    if request.session.has_key('aemail'):  
        del request.session['aemail']
    if request.method=="POST":
        em=request.POST.get('email')
        pw=request.POST.get('password')
        ad=jadmin.objects.filter(email=em,pas=pw)
        if ad:
            request.session['aemail']=em
            messages.success(request, "login successfull" )
            return redirect('/admindashboard')
        else:
            messages.error(request, "login error")

    return render(request,'adminlogin.html')
def adduniversity(request):
    un=university.objects.all()
    aname,aimg=getadmindetails(request)
    if request.method=='POST':
        univ=request.POST.get('university')
        add=request.POST.get('address')
        universityexist=university.objects.filter(univname=univ,address=add)
        if universityexist:
            messages.error(request,'Already Exists')
        else:
            uni=university.objects.create(univname=univ,address=add)
            uni.save()
            messages.success(request,'University Added')
    return render(request,'adduniversity.html',{'university':un,'aname':aname,'aimg':aimg})
def universityedit(request,id):
    un=university.objects.get(id=id)
    aname,aimg=getadmindetails(request)
    if request.method=='POST':
        univ=request.POST.get('university')
        add=request.POST.get('address')
        universityexist=university.objects.filter(univname=univ,address=add)
        if universityexist:
            messages.error(request,'Already Exist')
        else:
            un.univname=univ
            un.address=add
            un.save()
            messages.success(request,'University Edited')
            return redirect('/adduniversity')
    return render(request,'universityedit.html',{'university':un,'id':id,'aname':aname,'aimg':aimg})
def universitydelete(request,id):
    un=university.objects.get(id=id)
    un.delete()
    return redirect('/adduniversity')

def companyregistration(request):
    co=company.objects.all()
    if request.method=='POST':
        compname=request.POST.get('company')
        emailid=request.POST.get('email')
        phone=request.POST.get('phone')
        add=request.POST.get('address')
        password=request.POST.get('password')
        appr='AP'
        companyexist=company.objects.filter(cname=compname,email=emailid,phno=phone,address=add,pas=password,approve=appr)
        if companyexist:
            messages.error(request,'Already Exists')
        else:
            com=company.objects.create(cname=compname,email=emailid,phno=phone,address=add,pas=password,approve=appr)
            com.save()
            messages.success(request,'Company Added')
    return render(request,'companyregistration.html',{'company':co})

def companylogin(request):
    if request.session.has_key('cemail'):
        del request.session['cemail']
    if request.method=='POST':
        em=request.POST.get('email')
        pw=request.POST.get('password')
        co=company.objects.filter(email=em,pas=pw)
        if co:
            request.session['cemail']=em
            messages.success(request, 'login successful')
            return redirect('/companydashboard')
        else:
            messages.error(request, 'login error')
    return render(request,'companylogin.html')

def companydashboard(request):
    if request.session.has_key('cemail'):
        cmpname=getcompanydetails(request)
        ce=request.session['cemail']
        com=company.objects.filter(email=ce)
        for i in com:
            cname=i.cname
        joball=len(job.objects.filter(companyname=cname))
        stud={}
        cemail=request.session['cemail']
        com=company.objects.filter(email=cemail)
        for i in com:
            cname=i.cname
        jo=len(applyjob.objects.filter(compname=cname,approve='NA'))
        jo1=len(applyjob.objects.filter(compname=cname,approve='AP'))
        
        return render(request, 'companydashboard.html',{'cmpname':cmpname,'joball':joball,'jo':jo,'jo1':jo1})
    else:
        return redirect('/companylogin')

def collegedashboard(request):
    joball=len(job.objects.all())
    job1={}
    cemail=request.session['coemail']
    clgname=getcollegedetails(request)
    colobj=college.objects.filter(email=cemail)
    for i in colobj:
        clgname=i.clgname
    stuobj=student.objects.filter(clgname=clgname)
    for  i in stuobj:
        sname=i.stname
        semail=i.email
        applyjobob=applyjob.objects.filter(semail=semail,approve='NA')
        for j in applyjobob:
            cname=j.compname
            jobtitle=j.jobtitle
            cv=j.cv
            job1[j.id]={'sname':sname,'cname':cname,'jobtitle':jobtitle,'cv':cv,'clgname':clgname}
    jobap=len(job1)  
    job2={}
    cemail=request.session['coemail']
    colobj=college.objects.filter(email=cemail)
    for i in colobj:
        clgname=i.clgname
    stuobj=student.objects.filter(clgname=clgname)
    for  i in stuobj:
        sname=i.stname
        semail=i.email
        applyjobob=applyjob.objects.filter(semail=semail,approve='AP')
        for j in applyjobob:
            cname=j.compname
            jobtitle=j.jobtitle
            cv=j.cv
            job2[j.id]={'sname':sname,'cname':cname,'jobtitle':jobtitle,'cv':cv}
    jobap2=len(job2)                      
    return render(request, 'collegedashboard.html',{'joball':joball,'jobap':jobap,'jobap2':jobap2})

def collegeregistration(request):
    col=college.objects.all()
    un=university.objects.all()
    s=state.objects.all()
    ds1=district.objects.all()
    if request.method=='POST':
        clname=request.POST.get('college')
        uni=request.POST.get('university')
        clgcode=request.POST.get('code')
        add=request.POST.get('address')
        sta=request.POST.get('state')
        dis=request.POST.get('district')
        pin=request.POST.get('pincode')
        phone=request.POST.get('phno')
        emailid=request.POST.get('email')
        password=request.POST.get('password')
        appr='AP'
        collegeexist=college.objects.filter(clgname=clname,university=uni,collegecode=clgcode,address=add,statename=sta,districtname=dis,pincode=pin,email=emailid,phno=phone,pas=password,approve=appr)
        if collegeexist:
            messages.error(request,'Already Exists')
        else:
            coll=college.objects.create(clgname=clname,university=uni,collegecode=clgcode,address=add,statename=sta,districtname=dis,pincode=pin,email=emailid,phno=phone,pas=password,approve=appr)
            coll.save()
            messages.success(request,'College Added')
    return render(request,'collegeregistration.html',{'college':col,'university':un,'state':s,'district':ds1,})
def studentdashboard(request):
    if request.session.has_key('semail'):
        semail=request.session['semail']
        stname=getstudentdetails(request)
        alljob=len(job.objects.all())
        selectedjob=len(applyjob.objects.filter(semail=semail,approve='AP'))
        notselectedjob=len(applyjob.objects.filter(semail=semail,approve='NA'))
        return render(request, 'studentdashboard.html',{'alljob':alljob,'selectedjob':selectedjob,'notselectedjob':notselectedjob,'stname':stname})
    else:
        return redirect('/studentlogin')

def jobpost(request):
    jo=job.objects.all()
    ce=request.session['cemail']
    comp=company.objects.filter(email=ce)
    for i in comp:
        cname=i.cname
    if request.method=='POST':
        jtitle=request.POST.get('jobtitle')
        jdesc=request.POST.get('jobdescription')
        jloc=request.POST.get('joblocation')
        jsal=request.POST.get('salary')
        jcrit=request.POST.get('jobcriteria')
        jdept=request.POST.get('department')
        jskillreq=request.POST.get('skillrequired')
        jobexist=job.objects.filter(jbtitle=jtitle,jbdescript=jdesc,jbloc=jloc,sal=jsal,jbcritr=jcrit,dept=jdept,skillreq=jskillreq)
        if jobexist:
            messages.error(request,'Already Exists')
        else:
            jb=job.objects.create(jbtitle=jtitle,jbdescript=jdesc,jbloc=jloc,sal=jsal,jbcritr=jcrit,dept=jdept,skillreq=jskillreq,companyname=cname)
            jb.save()
            messages.success(request,'Job Added')
    return render(request,'jobpost.html',{'job':jo})

def jobpostdelete(request,id):
    jo=job.objects.get(id=id)
    jo.delete()
    return redirect('/jobpost')

def studentjob(request):
    jo=job.objects.all()
    return render(request,'studentjob.html',{'job':jo})

def showcompanyprofile(request,companyname):
    comp=company.objects.get(cname=companyname)
    print(comp)
    return render(request,'showcompanyprofile.html',{'company':comp})

def showjobpost(request,id):
    jo=job.objects.get(id=id)
    if request.method=='POST':
        compname=request.POST.get('companyname')
        jobtitle=request.POST.get('jobtitle')
        cv=request.FILES.get('uploadcv')
        semail=request.session['semail']
        applyjobexist=applyjob.objects.filter(compname=compname,jobtitle=jobtitle,semail=semail,cv=cv)
        if applyjobexist:
            messages.error(request,'Already Exists')
        else:
            jb=applyjob.objects.create(compname=compname,jobtitle=jobtitle,semail=semail,cv=cv,approve='NA')
            jb.save()
            messages.success(request,'Job Added')
    return render(request,'showjobpost.html',{'job':jo,'id':id})   

def adddistrict(request):
    s=state.objects.all()
    ds1=district.objects.all()
    aname,aimg=getadmindetails(request)
    if request.method=='POST':
        dis=request.POST.get('district')
        sta=request.POST.get('state')
        districtexist=district.objects.filter(districtname=dis,statename=sta)
        if districtexist:
            messages.error(request,'Already Exists')
        else:
             ds=district.objects.create(statename=sta,districtname=dis)
             ds.save()
             messages.success(request,'District Added')
    return render(request,'adddistrict.html',{'state':s,'district':ds1,'aname':aname,'aimg':aimg})

def editdistrict(request,id):
    ds1=district.objects.get(id=id)
    aname,aimg=getadmindetails(request)
    if request.method=='POST':
        dis=request.POST.get('district')
        sta=request.POST.get('state')
        districtexist=district.objects.filter(districtname=dis,statename=sta)
        if districtexist:
            messages.error(request,'Already Exist')
        else:
            ds1.districtname=dis
            ds1.statename=sta
            ds1.save()
            messages.success(request,'District Edited')
            return redirect('/adddistrict')
    return render(request,'editdistrict.html',{'district':ds1,'id':id,'aname':aname,'aimg':aimg})

def deletedistrict(request,id):
    ds1=district.objects.get(id=id)
    ds1.delete()
    return redirect('/adddistrict')

def addstate(request):
    ts=state.objects.all()
    aname,aimg=getadmindetails(request)
    if request.method=='POST':
        sta=request.POST.get('state')
        stateexist=state.objects.filter(statename=sta)
        if stateexist:
            messages.error(request,'Already Exists')
        else:
             st=state.objects.create(statename=sta)
             st.save()
             messages.success(request,'State Added')
    return render(request,'addstate.html',{'state':ts,'aname':aname,'aimg':aimg})

def editstate(request,id):
    ts=state.objects.get(id=id)
    aname,aimg=getadmindetails(request)
    if request.method=='POST':
        sta=request.POST.get('state')
        stateexist=state.objects.filter(statename=sta)
        if stateexist:
            messages.error(request,'Already Exist')
            return redirect('/addstate')
        else:
            ts.statename=sta
            ts.save()
            messages.success(request,'State Edited')
            return redirect('/addstate')
    return render(request,'editstate.html',{'state':ts,'id':id,'aname':aname,'aimg':aimg})

def deletestate(request,id):
    ts=state.objects.get(id=id)
    ts.delete()
    return redirect('/addstate')

def admindashboard(request):
    if request.session.has_key('aemail'):
        totaljob=job.objects.all()
        njob=len(totaljob)
        jo=len(applyjob.objects.filter(approve='NA'))
        jo1=len(applyjob.objects.filter(approve='AP'))
        aname,aimg=getadmindetails(request)
        return render(request,'admindashboard.html',{'aname':aname,'aimg':aimg,'njob':njob,'jo':jo,'jo1':jo1})
    else:
        return redirect('/adminlogin')

def approvecompany(request,id):
    co=company.objects.get(id=id)
    co.approve='AP'
    co.save()
    return redirect('/notapprovecompany')

def notapprovecompany(request):
    co=company.objects.filter(approve='NA')
    aname,aimg=getadmindetails(request)
    return render(request,'notapprovecompany.html',{'company':co,'aname':aname,'aimg':aimg})

def approvecollege(request,id):
    col=college.objects.get(id=id)
    col.approve='AP'
    col.save()
    return redirect('/notapprovecollege')

def notapprovecollege(request):
    col=college.objects.filter(approve='NA')
    aname,aimg=getadmindetails(request)
    return render(request,'notapprovecollege.html',{'college':col,'aname':aname,'aimg':aimg})

def addcompanyprofile(request):
    com = company.objects.all()
    if request.method == 'POST':
        n = request.POST.get('name')
        add = request.POST.get('address')
        web = request.POST.get('website')
        main = request.POST.get('office')
        br = request.POST.get('branch')
        pro = request.POST.get('project')
        ab = request.POST.get('aboutcompany')
        companyexist = companyprofile.objects.filter(name=n, address=add, website=web, mainoffice=main, branch=br, project=pro, about=ab)
        if companyexist:
            messages.error(request, 'Already Exists')
        else:
            com = companyprofile.objects.create(name=n, address=add, website=web, mainoffice=main, branch=br, project=pro, about=ab)
            com.save()
            messages.success(request, 'CompanyProfile Added')
    return render(request, 'addcompanyprofile.html', {'company': com})

def addcourse(request):
    cn=course.objects.all()
    aname,aimg=getadmindetails(request)
    if request.method=="POST":
        cour=request.POST.get('course')
        courseexist=course.objects.filter(coursename=cour)
        if courseexist:
            messages.error(request, "Already exists")
        else:
            co=course.objects.create(coursename=cour)
            co.save()
            messages.success(request, "Course Added" )
    return render(request,'addcourse.html',{'course':cn,'aname':aname,'aimg':aimg})

def editcourse(request,id):
    cn=course.objects.get(id=id)
    if request.method=="POST":
        cour=request.POST.get('course')
        courseexist=course.objects.filter(coursename=cour)
        if courseexist:
            messages.error(request, "Already exists")
        else:
            cn.coursename=cour
            #cn.anotherfield=value
            cn.save()
            messages.success(request, "Course Edited" )
            return redirect('/addcourse')
    return render(request,'editcourse.html',{'coursedetails':cn,'id':id})
def deletecourse(request,id):
    cn=course.objects.get(id=id)
    cn.delete()
    return redirect('/addcourse')

def adddept(request):
    co=course.objects.all()
    aname,aimg=getadmindetails(request)
    de=dept.objects.all()
    if request.method=="POST":
        cour=request.POST.get('course')
        dep=request.POST.get('dept')
        deptexist=dept.objects.filter(coursename=cour,deptname=dep)
        if deptexist:
            messages.error(request, "Already exists")
        else:
            deob=dept.objects.create(deptname=dep,coursename=cour)
            deob.save()
            messages.success(request, "Department Added" )
    return render(request,'adddept.html',{'dept':de,'course':co,'aname':aname,'aimg':aimg})
def editdept(request,id):
    dt=dept.objects.get(id=id)
    aname,aimg=getadmindetails(request)
    if request.method=="POST":
        dep=request.POST.get('dept')
        deptexist=dept.objects.filter(deptname=dep)
        if deptexist:
            messages.error(request, "Already exists")
        else:
            dt.deptname=dep
            #cn.anotherfield=value
            dt.save()
            messages.success(request, "Department Edited" )
            return redirect('/adddept')
    return render(request,'editdept.html',{'deptdetails':dt,'id':id,'aname':aname,'aimg':aimg})
def deletedept(request,id):
    dt=dept.objects.get(id=id)
    dt.delete()
    return redirect('/adddept')

def approvedcompanyreport(request):
    co=company.objects.filter(approve='AP')
    aname,aimg=getadmindetails(request)
    return render(request,'approvedcompanyreport.html',{'company':co,'aname':aname,'aimg':aimg})


def notapprovedcompanyreport(request):
    co=company.objects.filter(approve='NA')
    aname,aimg=getadmindetails(request)
    return render(request,'notapprovedcompanyreport.html',{'company':co,'aname':aname,'aimg':aimg})

def approvedcollegereport(request):
    col=college.objects.filter(approve='AP')
    aname,aimg=getadmindetails(request)
    return render(request,'approvedcollegereport.html',{'college':col,'aname':aname,'aimg':aimg})

def notapprovedcollegereport(request):
    col=college.objects.filter(approve='NA')
    aname,aimg=getadmindetails(request)
    return render(request,'notapprovedcollegereport.html',{'college':col,'aname':aname,'aimg':aimg})

def approvedstudentreport(request):
    stu=student.objects.filter(approve='AP')
    aname,aimg=getadmindetails(request)
    return render(request,'approvedstudentreport.html',{'student':stu,'aname':aname,'aimg':aimg})

def notapprovedstudentreport(request):
    stu=student.objects.filter(approve='NA')
    aname,aimg=getadmindetails(request)
    return render(request,'notapprovedstudentreport.html',{'student':stu,'aname':aname,'aimg':aimg})

def companyalljob(request):
    if request.session.has_key('cemail'):
        ce=request.session['cemail']
        com=company.objects.filter(email=ce)
        for i in com:
            cname=i.cname
        joball=job.objects.filter(companyname=cname)
        return render(request,'companyalljob.html',{'job':joball}) 
    else:
        return redirect('/companylogin')
def deletecompanyjob(request,id):
    jb=job.objects.get(id=id)
    jb.delete()
    return redirect('/companyalljob')

def selectedcandidates(request):
    if request.session.has_key('cemail'):
        stud={}
        cemail=request.session['cemail']
        com=company.objects.filter(email=cemail)
        for i in com:
            cname=i.cname
        jo=applyjob.objects.filter(compname=cname,approve='AP')
        
        for i in jo:
            seid=i.semail
            jobtitle=i.jobtitle
            cv=i.cv
            stu=student.objects.filter(email=seid)
            for j in stu:
                sname=j.stname
            stud[i.id]={'semail':seid,'jobtitle':jobtitle,'cv':cv}
        return render(request,'selectedcandidates.html',{'stud':stud})
    else:
        return redirect('/companylogin')

def studentresult(request):
    if request.session.has_key('semail'):
        semail=request.session['semail']
        jo=applyjob.objects.filter(semail=semail)
        job={}
        for i in jo:
            cname=i.compname
            jobtitle=i.jobtitle
            ap=i.approve
            if(ap=="AP"):
                res="Selected"
            else:
                res="Not Selected"
            job[i.id]={'cname':cname,'jobtitle':jobtitle,'res':res}
        return render(request,'studentresult.html',{'job':job})
    else:
        return redirect('/studentlogin')

def collegealljob(request):
    if request.session.has_key('coemail'):
        joball=job.objects.all()
        return render(request,'collegealljob.html',{'job':joball}) 
    else:
        return redirect('/collegelogin')
    
def studentlogin(request):
    if request.session.has_key('semail'):
        del request.session['semail']
    if request.method=='POST':
        em=request.POST.get('email')
        pw=request.POST.get('password')
        stucheck=student.objects.filter(email=em,approve='AP')
        if stucheck:
            stu=student.objects.filter(email=em,pas=pw)
            if stu:
                request.session['semail']=em
                messages.success(request, 'login successful')
                return redirect('/studentdashboard')
            else:
                messages.error(request, 'login error')
        else:
            messages.error(request, 'Student not approved please contact to admin')
    return render(request,'studentlogin.html')

def studentregistration(request):
    stu=student.objects.all()
    un=university.objects.all()
    s=state.objects.all()
    ds1=district.objects.all()
    col=college.objects.all()
    if request.method=='POST':
        stname=request.POST.get('stname')
        faname=request.POST.get('faname')
        moname=request.POST.get('moname')
        add=request.POST.get('address')
        sta=request.POST.get('state')
        dis=request.POST.get('district')
        clname=request.POST.get('college')
        emailid=request.POST.get('email')
        phone=request.POST.get('phno')
        uni=request.POST.get('university')
        password=request.POST.get('password')
        appr='NA'
        studentexist=student.objects.filter(stname=stname,faname=faname,moname=moname,address=add,statename=sta,districtname=dis,email=emailid,phno=phone,university=uni,clgname=clname,pas=password,approve=appr)
        if studentexist:
            messages.error(request,'Already Exists')
        else:
            st=student.objects.create(stname=stname,faname=faname,moname=moname,address=add,statename=sta,districtname=dis,email=emailid,phno=phone,university=uni,clgname=clname,pas=password,approve=appr)
            st.save()
            messages.success(request,'Student Added')
    return render(request,'studentregistration.html',{'student':stu,'college':col,'university':un,'state':s,'district':ds1})

def collegewiseapplication(request):
    if request.session.has_key('coemail'):
        job={}
        cemail=request.session['coemail']
        colobj=college.objects.filter(email=cemail)
        for i in colobj:
            clgname=i.clgname
        stuobj=student.objects.filter(clgname=clgname)
        for  i in stuobj:
            sname=i.stname
            semail=i.email
            applyjobob=applyjob.objects.filter(semail=semail,approve='NA')
            for j in applyjobob:
                cname=j.compname
                jobtitle=j.jobtitle
                cv=j.cv
                job[j.id]={'sname':sname,'cname':cname,'jobtitle':jobtitle,'cv':cv}
            print(job)
        return render(request,'collegewiseapplication.html',{'job':job})
    else:
        return redirect('/collegelogin')

def collegewiseselectedjob(request):
    if request.session.has_key('coemail'):
        job={}
        cemail=request.session['coemail']
        colobj=college.objects.filter(email=cemail)
        for i in colobj:
            clgname=i.clgname
        stuobj=student.objects.filter(clgname=clgname)
        for  i in stuobj:
            sname=i.stname
            semail=i.email
            applyjobob=applyjob.objects.filter(semail=semail,approve='AP')
            for j in applyjobob:
                cname=j.compname
                jobtitle=j.jobtitle
                cv=j.cv
                job[j.id]={'sname':sname,'cname':cname,'jobtitle':jobtitle,'cv':cv}
            print(job)
        return render(request,'collegewiseselectedjob.html',{'job':job})
    else:
        return redirect('/collegelogin')
    
def notapprovestudent(request):
    stu=student.objects.filter(approve='NA')
    aname,aimg=getadmindetails(request)
    return render(request,'notapprovestudent.html',{'student':stu,'aname':aname,'aimg':aimg})

def approvestudent(request,id):
    stu=student.objects.get(id=id)
    stu.approve='AP'
    stu.save()
    return redirect('/notapprovestudent')

def collegelogin(request):
    if request.session.has_key('coemail'):
        del request.session['coemail']
    if request.method=='POST':
        em=request.POST.get('email')
        pw=request.POST.get('password')
        colcheck=college.objects.filter(email=em,approve='AP')
        if colcheck:
            col=college.objects.filter(email=em,pas=pw)
            if col:
                request.session['coemail']=em
                messages.success(request, 'login successful')
                return redirect('/collegedashboard')
            else:
                messages.error(request, 'login error')
        else:
            messages.error(request, 'College not approved please contact to admin')
    return render(request,'collegelogin.html')
def showstudentdetails(request,email):
    stu=student.objects.get(email=email)
    #print(stu)
    return render(request,'showstudentdetails.html',{'stu':stu})
def register(request):
    return render(request,'register.html')
def login(request):
    return render(request,'login.html')
    
def showallappliedjob(request):
    if request.session.has_key('cemail'):
        stud={}
        cemail=request.session['cemail']
        com=company.objects.filter(email=cemail)
        for i in com:
            cname=i.cname
        jo=applyjob.objects.filter(compname=cname,approve='NA')
        
        for i in jo:
            seid=i.semail
            jobtitle=i.jobtitle
            cv=i.cv
            stu=student.objects.filter(email=seid)
            for j in stu:
                sname=j.stname
            stud[i.id]={'semail':seid,'jobtitle':jobtitle,'cv':cv}
        return render(request,'showallappliedjob.html',{'stud':stud})
    else:
        return redirect('/companylogin')

def eligiblestudent(request,id):
     stu=applyjob.objects.get(id=id)
     stu.approve='AP'
     stu.save()
     return redirect('/showallappliedjob')    
    
      