#Muhammad Taha , Muhammad Junaid CE-44 syn B
#this is the first question of Double weightage assignment where we have to compute Semester GPA and CGPA
LCA=input("Enter your grades in LCA: ")
lcahrs=int(input("Enter your LCA hrs: "))
CO=(input("Enter your grades in CO: "))
cohrs=int(input("Enter your CO hrs: "))
Calculus=(input("Enter your grades in Calculus: "))
calculushrs=int(input("Enter your Calculus hrs: "))
Islamiat=(input("Enter your grades in Islamiat: "))
islamiathrs=int(input("Enter your Islamiat hrs: "))
PakStudy=(input("Enter your grades in PakStudy: "))
pakstudyhrs=int(input("Enter your PakStudy hrs: "))
Workshop=(input("Enter your grades in Workshop: "))
workshophrs=int(input("Enter your Workshop hrs: "))
English=(input("Enter your grades in English: "))
englishhrs=int(input("Enter your English hrs: "))
previous=float(input("Enter your previous CGPA: "))
lcamarks=0
if LCA.capitalize()=="A":
      lcamarks=lcamarks+4
elif LCA.capitalize()=="B+":
    lcamarks=lcamarks+3.5
elif LCA.capitalize()=="B":
    lcamarks=lcamarks+3
elif LCA.capitalize()=="C+":
    lcamarks=lcamarks+2.5
elif LCA.capitalize()=="C":
    lcamarks=lcamarks+2
elif LCA.capitalize()=="D+":
    lcamarks=lcamarks+1.5
elif LCA.capitalize()=="D":
    lcamarks=lcamarks+1
elif LCA.capitalize()=="F":
    lcamarks=lcamarks+0.5
COmarks=0
if CO.capitalize()=="A":
    COmarks=COmarks+4
elif CO.capitalize()=="B+":
    COmarks=COmarks+3.5
elif CO.capitalize()=="B":
    COmarks=COmarks+3
elif CO.capitalize()=="C+":
    COmarks=COmarks+2.5
elif CO.capitalize()=="C":
    COmarks=COmarks+2
elif CO.capitalize()=="D+":
    COmarks=COmarks+1.5
elif CO.capitalize()=="D":
    COmarks=COmarks+1
elif CO.capitalize()=="F":
    COmarks=COmarks+0.5
Calculusmarks=0
if Calculus.capitalize()=="A":
    Calculusmarks=Calculusmarks+4
elif Calculus.capitalize()=="B+":
    Calculusmarks=Calculusmarks+3.5
elif Calculus.capitalize()=="B":
    Calculusmarks=Calculusmarks+3
elif Calculus.capitalize()=="C+":
    Calculusmarks=Calculusmarks+2.5
elif Calculus.capitalize()=="C":
    Calculusmarks=Calculusmarks+2
elif Calculus.capitalize()=="D+":
    Calculusmarks=Calculusmarks+1.5
elif Calculus.capitalize()=="D":
    Calculusmarks=Calculusmarks+1
elif Calculus.capitalize()=="F":
    Calculusmarks=Calculusmarks+0.5
Islamiatmarks=0
if Islamiat.capitalize()=="A":
    Islamiatmarks=Islamiatmarks+4
elif Islamiat.capitalize()=="B+":
    Islamiatmarks=Islamiatmarks+3.5
elif Islamiat.capitalize()=="B":
    Islamiatmarks=Islamiatmarks+3
elif Islamiat.capitalize()=="C+":
    Islamiatmarks=Islamiatmarks+2.5
elif Islamiat.capitalize()=="C":
    Islamiatmarks=Islamiatmarks+2
elif Islamiat.capitalize()=="D+":
    Islamiatmarks=Islamiatmarks+1.5
elif Islamiat.capitalize()=="D":
    Islamiatmarks=Islamiatmarks+1
elif Islamiat.capitalize()=="F":
    Islamiatmarks=Islamiatmarks+0.5
PakStudymarks=0
if PakStudy.capitalize()=="A":
    PakStudymarks=PakStudymarks+4
elif PakStudy.capitalize()=="B+":
    PakStudymarks=PakStudymarks+3.5
elif PakStudy.capitalize()=="B":
    PakStudymarks=PakStudymarks+3
elif PakStudy.capitalize()=="C+":
    PakStudymarks=PakStudymarks+2.5
elif PakStudy.capitalize()=="C":
    PakStudymarks=PakStudymarks+2
elif PakStudy.capitalize()=="D+":
    PakStudymarks=PakStudymarks+1.5
elif PakStudy.capitalize()=="D":
    PakStudymarks=PakStudymarks+1
elif PakStudy.capitalize()=="F":
    PakStudymarks=PakStudymarks+0.5
Workshopmarks=0
if Workshop.capitalize()=="A":
    Workshopmarks=Workshopmarks+4
elif Workshop.capitalize()=="B+":
    Workshopmarks=Workshopmarks+3.5
elif Workshop.capitalize()=="B":
    Workshopmarks=Workshopmarks+3
elif Workshop.capitalize()=="C+":
    Workshopmarks=Workshopmarks+2.5
elif Workshop.capitalize()=="C":
    Workshopmarks=Workshopmarks+2
elif Workshop.capitalize()=="D+":
    Workshopmarks=Workshopmarks+1.5
elif Workshop.capitalize()=="D":
    Workshopmarks=Workshopmarks+1
elif Workshop.capitalize()=="F":
    Workshopmarks=Workshopmarks+0.5
Englishmarks=0
if English.capitalize()=="A":
    Englishmarks=Englishmarks+4
elif English.capitalize()=="B+":
    Englishmarks=Englishmarks+3.5
elif English.capitalize()=="B":
    Englishmarks=Englishmarks+3
elif English.capitalize()=="C+":
    Englishmarks=Englishmarks+2.5
elif English.capitalize()=="C":
    Englishmarks=Englishmarks+2
elif English.capitalize()=="D":
    Englishmarks=Englishmarks+1
elif English.capitalize()=="D+":
    Englishmarks=Englishmarks+1.5
elif English.capitalize()=="F":
    Englishmarks=Englishmarks+0.5
semestercredithrs=lcahrs+workshophrs+englishhrs+cohrs+islamiathrs+calculushrs+pakstudyhrs
score=(lcamarks*lcahrs)+(COmarks*cohrs)+(Calculusmarks*calculushrs)+(Workshopmarks*workshophrs)+(Englishmarks*englishhrs)+(islamiathrs*islamiathrs)+(PakStudymarks*pakstudyhrs)
SGPA=score/semestercredithrs
CGPA=(SGPA+previous)/2
print("Your Semester GPA is: "+str(SGPA))
print("Your updated CGPA is: "+str(CGPA))


















