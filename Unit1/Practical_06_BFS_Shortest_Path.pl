% Practical 6: Breadth-First Search shortest path in a graph
% Run: swipl -s Practical_06_BFS_Shortest_Path.pl

% Undirected graph edges.
edge(a, b). edge(b, a).
edge(a, c). edge(c, a).
edge(b, d). edge(d, b).
edge(c, e). edge(e, c).
edge(d, f). edge(f, d).
edge(e, f). edge(f, e).
edge(f, g). edge(g, f).

% bfs/3 returns a shortest path from Start to Goal.
bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, ReversePath),
    reverse(ReversePath, Path).

% Queue stores paths in reverse order. The first path reaching Goal is shortest.
bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]).
bfs_queue([Path|Queue], Goal, Result) :-
    Path = [Current|_],
    findall([Next|Path],
            (edge(Current, Next), \+ member(Next, Path)),
            NewPaths),
    append(Queue, NewPaths, UpdatedQueue),
    bfs_queue(UpdatedQueue, Goal, Result).

% Example query:
% ?- bfs(a, g, Path).
