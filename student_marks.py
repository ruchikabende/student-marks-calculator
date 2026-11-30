name = input("Enter Name: ")
m1 = int(input("Enter marks in subject 1: "))
m2 = int(input("Enter marks in subject 2: "))
m3 = int(input("Enter marks in subject 3: "))
m4 = int(input("Enter marks in subject 4: "))
m5 = int(input("Enter marks in subject 5: "))
tot = m1 + m2 + m3 + m4 + m5
avg = tot/5
if avg >= 90:
  print("Grade A")
elif avg >= 80:
  print("Grade B")
elif avg >= 70:
  print("Grade C")
elif avg >= 60:
  print("Grade D")
else:
  print("Grade F")
print("Name: ",name)
print("Total Marks: ",tot)
print("Average: ",avg)
