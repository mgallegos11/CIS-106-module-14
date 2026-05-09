# -*- coding: utf-8 -*-
"""
Created on Sat May  9 13:15:33 2026

@author: maria
"""

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def compute_bonus(self, rate):
        bonus = self.salary * rate
        return bonus


# Create object
emp1 = Employee("John Smith", 50000)

# Input bonus rate
rate = float(input("Enter bonus rate as decimal: "))

# Compute bonus
bonus_amount = emp1.compute_bonus(rate)

# Display results
print("Employee Name:", emp1.name)
print("Salary: $", emp1.salary)
print("Bonus Amount: $", bonus_amount)
