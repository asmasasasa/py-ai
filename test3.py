"""
Day 4 Activity: Parse nested dictionaries (student database).
Tasks:
1) Get Alice's AI301 grade
2) Calculate Bob's GPA (weighted by credits)
3) Find all students in CS101
4) Get average grade across all courses
5) Find student with highest GPA
"""

students = {
    "S001": {
        "name": "Alice Chen",
        "courses": {
            "CS101": {"grade": 92, "credits": 3},
            "MATH201": {"grade": 88, "credits": 4},
            "AI301": {"grade": 95, "credits": 3},
        },
        "advisor": "Dr. Smith",
    },
    "S002": {
        "name": "Bob Lee",
        "courses": {
            "CS101": {"grade": 85, "credits": 3},
            "MATH201": {"grade": 90, "credits": 4},
        },
        "advisor": "Dr. Patel",
    },
}


#1) Get Alice's AI301 grade
a=students\
    ["S001"]\
        ["courses"]\
        ["AI301"]\
        ["grade"]
print(a)

#2) Calculate Bob's GPA (weighted by credits)
s=students\
    ["S002"]\
    ["courses"]


c=sum(s["grade"] * s["credits"] for s in s.values())
m=c//sum(s["credits"] for s in s.values())

print(m)
#Find all students in CS101
p=[student["name"] for student in students.values() if "CS101" in student["courses"]]
print(p)
 

# TODO: Implement the tasks above using nested dict access.
