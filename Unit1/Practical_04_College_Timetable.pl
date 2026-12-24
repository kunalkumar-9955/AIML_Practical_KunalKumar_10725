% Practical 4: College timetable knowledge base
% Run: swipl -s Practical_04_College_Timetable.pl

% timetable(Day, Period, Subject, Faculty, Room).
timetable(monday, 1, mathematics, 'Dr Sharma', room_101).
timetable(monday, 2, python, 'Ms Verma', lab_1).
timetable(monday, 3, physics, 'Dr Singh', room_202).
timetable(tuesday, 1, database_systems, 'Mr Kumar', lab_2).
timetable(tuesday, 2, mathematics, 'Dr Sharma', room_101).
timetable(wednesday, 1, python, 'Ms Verma', lab_1).
timetable(wednesday, 2, ai_fundamentals, 'Dr Rao', room_203).
timetable(thursday, 1, physics, 'Dr Singh', room_202).
timetable(friday, 1, ai_fundamentals, 'Dr Rao', room_203).

% Query all classes handled by a faculty member.
faculty_classes(Faculty, Day, Period, Subject, Room) :-
    timetable(Day, Period, Subject, Faculty, Room).

% Find the faculty and room for a subject.
subject_details(Subject, Day, Period, Faculty, Room) :-
    timetable(Day, Period, Subject, Faculty, Room).

% Find which subject is taught in a room.
room_schedule(Room, Day, Period, Subject, Faculty) :-
    timetable(Day, Period, Subject, Faculty, Room).

% Example queries:
% ?- faculty_classes('Dr Sharma', Day, Period, Subject, Room).
% ?- subject_details(python, Day, Period, Faculty, Room).
% ?- room_schedule(lab_1, Day, Period, Subject, Faculty).
