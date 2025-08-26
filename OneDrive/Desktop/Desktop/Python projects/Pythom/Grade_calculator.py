M=int(input("marks in maths:"))
S=int(input("marks in science:"))
E=int(input("marks in english:"))

total_marks=M+S+E
avg_marks=total_marks/3

percentage=(total_marks/300)*100
grade=""

if percentage >90:
   grade="A"
elif percentage>80 and percentage<=80:
   grade="B"
elif percentage>70 and percentage<=70:
   grade="C"
else:
   grade="pass"

   print(f"Total marks={total_marks} \naverage marks={avg_marks} \nGrade={grade}")