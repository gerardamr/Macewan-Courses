class Course():
    def __init__(self,number):
        self.number = int(number)
        self.title = None
        self.subject = None
        self.prereq = None

    def __str__(self):
        return f"{self.number}"
    def __repr__(self):
        return f"Math {self.number}"

    def info(self):
        print(f"Math {self.number}")
        print(f"{self.title}")
        print(f"Prereq: {self.prereq}")


    def add_title(self, title):
        if self.title != None:
            print("already have a title")
            return
        self.title = title

    def add_subject(self,subject):
        if self.subject != None:
            print("already have a subject")
            return
        self.subject = subject

    def add_prereq(self, course):
        if not isinstance(course, Course):
            print("Not a Course Class")
            return
        if self.prereq == None:
            self.prereq = []
        if course in self.prereq:
            return
        if course.prereq != None:
            self.prereq.extend(course.prereq)
        self.prereq.append(course)
        

    def remove_prereq(self, course):
        if not isinstance(course, Course):
            print("Not a Course Class")
            return
        if (self.prereq == None) or not (isinstance(self.prereq, list)):
            print("Empty prereq")
            return
        self.prereq.remove(course)
        print("removed prereq")

    def clean_prereq(self):
        temp = []
        if self.prereq == None:
            return
        for item in self.prereq:
            if item in temp:
                continue
            temp.append(item)
        new = sorted(temp)
        self.prereq = new

    def print_prereq(self):
        if self.prereq == None:
            return None
        return f"{self.prereq}"

    def __gt__(self, other):
        return self.number < other.number
    def __ge__(self, other):
        return self.number <= other.number
    def __lt__(self, other):
        return self.number > other.number
    def __le__(self, other):
        return self.number >= other.number
    def __eq__(self, other):
        return self.number == other.number
    def __ne__(self, other):
        return self.number != other.number
    
def make_math(FILE):
    pass

def main():
    print("Making Math Courses")
    with open('./MacewanCourses/MathCourses.txt', 'r') as file:
        #initialize dictionary Math[course number]: Course Class
        Math = {}
        MathCourses_list = file.readlines()
        #print(MathCourses_list)
        for courses in MathCourses_list:
            if courses == "course_number,course_title,prerequisites\n":
                continue
            #course_number,course_title,prerequisites
            l = courses.split(",")
            # print(l[0])
            Math[l[0]] = Course(l[0])
            Math[l[0]].add_title(l[1])
            Math[l[0]].add_subject("Math")
            i = 2
            
            while i != len(l):
                if l[i] in Math.keys():
                    Math[l[0]].add_prereq(Math[l[i]])
                i+=1

            Math[l[0]].clean_prereq()

        for num in Math:
            Math[num].info()
            print("-"*15)
main()