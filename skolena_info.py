
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def average_grade(self):
        return sum(self.grade) / len(self.grade)
    
    def max_grade(self):
        return max(self.grade)

    def show_info(self):
        print("Vidējā atzīme:", self.average_grade())
        print("Maksimālā atzīme:", self.max_grade())
        
        if self.average_grade() >= 4:
            print(self.name, "ir sekmīgs skolēns ar vidējo atzīmi", self.average_grade())
            
        else:
            print(self.name, "nav sekmīgs skolēns ar vidējo atzīmi", self.average_grade())

student1 = Student("Ilze", [4, 4, 4, 4, 4])

student1.show_info()