% Practical 8: A* Search using f(n)=g(n)+h(n)
% Run: swipl -s Practical_08_A_Star_Search.pl

% Directed edges with actual step costs.
edge(a,b,2). edge(a,c,4). edge(b,d,3). edge(b,e,5).
edge(c,e,1). edge(d,g,4). edge(e,g,2).

% Admissible heuristic estimates to goal g for this example.
heuristic(a,6). heuristic(b,5). heuristic(c,3).
heuristic(d,3). heuristic(e,1). heuristic(g,0).

% Frontier entries are [F,G,ReversePath].
a_star(Start, Goal, Path, Cost) :-
    heuristic(Start, H),
    a_star_loop([[H,0,[Start]]], Goal, Path, Cost).

a_star_loop([[_,Cost,[Goal|Rest]]|_], Goal, Path, Cost) :-
    reverse([Goal|Rest], Path).
a_star_loop([[_,G,[Current|Visited]]|Frontier], Goal, Path, Cost) :-
    findall([F2,G2,[Next,Current|Visited]],
        (edge(Current,Next,Step), \+ member(Next,[Current|Visited]),
         G2 is G+Step, heuristic(Next,H), F2 is G2+H),
        Children),
    append(Frontier,Children,All),
    sort_frontier(All,Sorted),
    a_star_loop(Sorted,Goal,Path,Cost).

% Sort frontier by f-score (first field).
sort_frontier(Entries, Sorted) :- predsort(compare_f, Entries, Sorted).
compare_f(Order,[F1,_,_],[F2,_,_]) :- compare(Order,F1,F2).

% Example: ?- a_star(a,g,Path,Cost).
