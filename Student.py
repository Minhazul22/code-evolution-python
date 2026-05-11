# ── Student Class ─────────────────────────────────────────────────────────────

class Student:
    def __init__(self, name, mark1, mark2, mark3):
        self.name  = name
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3

    # Average of 3 marks
    def calculate_average(self):
        return (self.mark1 + self.mark2 + self.mark3) / 3

    # Grade based on average — like a switch/if ladder
    def get_grade(self):
        average = self.calculate_average()
        if average >= 90:   return "A"
        elif average >= 75: return "B"
        elif average >= 60: return "C"
        else:               return "F"

    # For humans — called by print()  |  Java: toString()
    def __str__(self):
        return f"Name: {self.name}"

    # For developers — called by repr() and debugger  |  Java: debugger watch
    def __repr__(self):
        return f"Student(name={self.name}, marks={[self.mark1, self.mark2, self.mark3]})"

    # Compare two students by average  |  Java: equals()
    def __eq__(self, other):
        return self.calculate_average() == other.calculate_average()

    # Enables sorted(), min(), max()  |  Java: compareTo()
    def __lt__(self, other):
        return self.calculate_average() < other.calculate_average()

    # Print full student report
    def display_report(self):
        print(f"Student : {self.name}")
        print(f"Average : {self.calculate_average():.2f}")
        print(f"Grade   : {self.get_grade()}")


# ── GradStudent — inherits Student ────────────────────────────────────────────

class GradStudent(Student):
    def __init__(self, name, mark1, mark2, mark3, degree):
        super().__init__(name, mark1, mark2, mark3)  # call parent __init__
        self.degree = degree

    # Overrides parent display_report — adds degree line
    def display_report(self):
        super().display_report()                     # reuse parent report
        print(f"Degree  : {self.degree}")

    # True if average >= 85
    def is_distinction(self):
        return self.calculate_average() >= 85


# ── Input Helper ──────────────────────────────────────────────────────────────

# Keeps asking until user enters a valid number — like input validation in C
def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid — please enter a valid number.")


# ── Main ──────────────────────────────────────────────────────────────────────

# Create two students from user input
s1 = Student(
    input("Enter name: "),
    get_float("Enter mark 1: "),
    get_float("Enter mark 2: "),
    get_float("Enter mark 3: ")
)
s2 = Student(
    input("Enter name: "),
    get_float("Enter mark 1: "),
    get_float("Enter mark 2: "),
    get_float("Enter mark 3: ")
)

# Test __str__ and display_report
print(s1)
print(s2)
s1.display_report()
s2.display_report()

print("---")

# GradStudent examples
g1 = GradStudent("Amir", 88, 44, 66, "CSE")
g1.display_report()
print("Distinction?", g1.is_distinction())

print("---")

# Mixed list — Student and GradStudent together (Polymorphism)
students = [
    Student("Ali",       80, 75, 90),
    GradStudent("Sara",  88, 91, 85, "CSE"),
    Student("Omar",      55, 60, 50),
    GradStudent("Leila", 92, 88, 95, "AI"),
]

for student in students:
    student.display_report()                        # calls correct version — polymorphism
    if isinstance(student, GradStudent):            # check if GradStudent
        if student.is_distinction():
            print("🏆 Distinction!")
    print("---")

# sorted() and max() work because __lt__ is defined
best   = max(students)
ranked = sorted(students)                           # ascending by average

print(f"\nTop student: {best}")                    # uses __str__
print(f"Debug info : {repr(best)}")                # uses __repr__
print(f"Equal avg? : {students[0] == students[1]}") # uses __eq__