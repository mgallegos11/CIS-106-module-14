# -*- coding: utf-8 -*-
"""

@author: maria
"""

class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits
    def compute_tuition(self):

        # Dictionary
        tuition_rates = {
            "I": 250,
            "O": 500,
            "X": 800,
            "G": 250
        }

        rate = tuition_rates[self.district_code]

        tuition = self.credits * rate

        return tuition
student1 = Student("Ana", "Garcia", "I", 12)
student2 = Student("Mark", "Brown", "O", 12)
student3 = Student("Lina", "Chen", "X", 12)
student4 = Student("Jake", "Wilson", "G", 12)

print(student1.first_name, student1.last_name,
      "Tuition: $", student1.compute_tuition())

print(student2.first_name, student2.last_name,
      "Tuition: $", student2.compute_tuition())

print(student3.first_name, student3.last_name,
      "Tuition: $", student3.compute_tuition())

print(student4.first_name, student4.last_name,
      "Tuition: $", student4.compute_tuition())