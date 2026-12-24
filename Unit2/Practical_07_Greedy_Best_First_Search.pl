% Practical 7: Greedy Best-First Search
% Run: swipl -s Practical_07_Greedy_Best_First_Search.pl

% Directed weighted edges; edge cost is not used by Greedy Best-First.
edge(a,b). edge(a,c). edge(b,d). edge(b,e). edge(c,f). edge(e,g). edge(f,g).

% Estimated distance (heuristic) from each node to goal g.
heuristic(a, 7). heuristic(b, 6). heuristic(c, 4).
heuristic(d, 5). heuristic(e, 2). heuristic(f, 1). heuristic(g, 0).

% Select the frontier path whose last node has the smallest heuristic.
greedy_best_first(Start, Goal, Path) :-
    greedy([[Start]], Goal, ReversePath),
    reverse(ReversePath, Path).

greedy([[Goal|Rest]|_], Goal, [Goal|Rest]).
greedy(Frontier, Goal, Result) :-
    select_best(Frontier, [Current|Path], Remaining),
    findall([Next,Current|Path],
            (edge(Current, Next), \+ member(Next, [Current|Path])),
            Children),
    append(Remaining, Children, NewFrontier),
    greedy(NewFrontier, Goal, Result).

select_best([P|Ps], Best, Remaining) :-
    best_path(Ps, P, Best, Remaining).
best_path([], Best, Best, []).
best_path([P|Ps], CurrentBest, Best, [Other|Rest]) :-
    path_h(P, HP), path_h(CurrentBest, HC),
    (HP < HC -> NextBest=P, Other=CurrentBest ; NextBest=CurrentBest, Other=P),
    best_path(Ps, NextBest, Best, Rest).
path_h([Node|_], H) :- heuristic(Node, H).

% Example: ?- greedy_best_first(a, g, Path).
