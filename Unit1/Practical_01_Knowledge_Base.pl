% Practical 1: Student-Course Knowledge Base
% Run with SWI-Prolog: swipl -s Practical_01_Knowledge_Base.pl
% Example queries are shown at the bottom.

% Facts: student(StudentName) and course(CourseName).
student(aman).
student(riya).
student(karan).

course(python).
course(machine_learning).
course(database_systems).

% Enrollment facts connect students with courses.
enrolled(aman, python).
enrolled(aman, database_systems).
enrolled(riya, machine_learning).
enrolled(karan, python).

% Rule: a student is taking a course if an enrollment fact exists.
taking_course(Student, Course) :-
    enrolled(Student, Course).

% Rule: two students are classmates if they share a course.
classmates(Student1, Student2) :-
    enrolled(Student1, Course),
    enrolled(Student2, Course),
    Student1 \= Student2.

% Example queries:
% ?- taking_course(aman, Course).
% ?- classmates(aman, Who).
% ?- student(riya).
