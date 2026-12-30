class Course:
    def __init__(self, title, instructor, capacity):
        self.title = title
        self.instructor = instructor
        self.capacity = capacity
        self.students = []

    def enroll(self, student_name):
        if student_name in self.students:
            print(f"{student_name} is already enrolled.")
        elif len(self.students) >= self.capacity:
            print(f"Course {self.title} is full.")
        else:
            self.students.append(student_name)
            print(f"{student_name} enrolled successfully.")

    def get_status(self):
        enrolled = len(self.students)
        remaining = self.capacity - enrolled
        completion = (enrolled / self.capacity * 100) if self.capacity > 0 else 0
        return {
            "enrolled": enrolled,
            "remaining": remaining,
            "completion_percentage": completion
        }

    def __str__(self):
        return (f"Course: {self.title}\n"
                f"Instructor: {self.instructor}\n"
                f"Enrolled students: {len(self.students)}")

    def __gt__(self, other):
        return len(self.students) > len(other.students)


def main():
    course1 = Course("Python Basics", "Sara Ahmadi", 4)
    course2 = Course("Computer Networks", "Ali Karimi", 3)
    course1.enroll("reza")
    course1.enroll("mina")
    course1.enroll("nima")
    course1.enroll("reza")
    course2.enroll("sara")
    course2.enroll("amir")
    print()
    print(course1)
    print("Status:", course1.get_status())
    print()
    print(course2)
    print("Status:", course2.get_status())

    if course1 > course2:
        print("\nPython Basics has more enrolled students.")
    elif course2 > course1:
        print("\nComputer Networks has more enrolled students.")
    else:
        print("\nBoth courses have the same number of enrolled students.")

if __name__ == "__main__":
    main()