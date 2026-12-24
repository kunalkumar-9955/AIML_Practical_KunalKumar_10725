% Practical 2: Arithmetic, Factorial and Fibonacci using recursion
% Run: swipl -s Practical_02_Recursion.pl

% Basic arithmetic predicates.
add(A, B, Result) :- Result is A + B.
subtract(A, B, Result) :- Result is A - B.
multiply(A, B, Result) :- Result is A * B.
divide(A, B, Result) :-
    B =\= 0,
    Result is A / B.

% Factorial: base case and recursive case.
factorial(0, 1).
factorial(N, Result) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, Previous),
    Result is N * Previous.

% Fibonacci sequence: fib(N, Value), where fib(0)=0 and fib(1)=1.
fibonacci(0, 0).
fibonacci(1, 1).
fibonacci(N, Result) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fibonacci(N1, A),
    fibonacci(N2, B),
    Result is A + B.

% Example queries:
% ?- factorial(5, X).
% ?- fibonacci(7, X).
% ?- add(10, 5, X).
