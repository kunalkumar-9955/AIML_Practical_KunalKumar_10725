% Practical 5: Rule-based student performance classification
% Run: swipl -s Practical_05_Student_Performance.pl

% Marks are out of 100.
marks(aman, 92).
marks(riya, 76).
marks(karan, 48).
marks(neha, 85).
marks(rohit, 32).

% Classification rules. The cut (!) makes categories mutually exclusive.
performance(Student, topper) :-
    marks(Student, Score),
    Score >= 85, !.
performance(Student, average) :-
    marks(Student, Score),
    Score >= 40,
    Score < 85, !.
performance(Student, fail) :-
    marks(Student, Score),
    Score < 40.

% Find every student with a given category.
students_in_category(Category, Students) :-
    findall(Student, performance(Student, Category), Students).

% Example queries:
% ?- performance(aman, Category).
% ?- students_in_category(topper, Students).
