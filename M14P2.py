# -*- coding: utf-8 


class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits
    def compute_tuition(self):

        if self.district_code == "I":
            tuition = self.credits * 250

        else:
            tuition = self.credits * 500

        return tuition


student1 = Student("Maria", "Lopez", "I", 12)

student2 = Student("James", "Brown", "O", 12)

tuition1 = student1.compute_tuition()
tuition2 = student2.compute_tuition()

print("Student:", student1.first_name, student1.last_name)
print("District Code:", student1.district_code)
print("Credits:", student1.credits)
print("Tuition Owed: $", tuition1)

print()

print("Student:", student2.first_name, student2.last_name)
print("District Code:", student2.district_code)
print("Credits:", student2.credits)
print("Tuition Owed: $", tuition2)