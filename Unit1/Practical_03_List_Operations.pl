% Practical 3: List append, reverse, member search and length
% Run: swipl -s Practical_03_List_Operations.pl

% Append two lists recursively.
my_append([], List, List).
my_append([Head|Tail], List2, [Head|Result]) :-
    my_append(Tail, List2, Result).

% Reverse a list using an accumulator.
my_reverse(List, Reversed) :-
    reverse_acc(List, [], Reversed).
reverse_acc([], Accumulator, Accumulator).
reverse_acc([Head|Tail], Accumulator, Result) :-
    reverse_acc(Tail, [Head|Accumulator], Result).

% Check whether an element occurs in a list.
my_member(Element, [Element|_]).
my_member(Element, [_|Tail]) :-
    my_member(Element, Tail).

% Calculate list length recursively.
my_length([], 0).
my_length([_|Tail], Length) :-
    my_length(Tail, Rest),
    Length is Rest + 1.

% Example queries:
% ?- my_append([1,2], [3,4], X).
% ?- my_reverse([a,b,c], X).
% ?- my_member(b, [a,b,c]).
% ?- my_length([a,b,c], X).
