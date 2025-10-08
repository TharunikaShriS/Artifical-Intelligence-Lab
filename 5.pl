% Base case: move 1 disk
move(1, From, To, _) :-
    write('Move the top disk from '), write(From), write(' to '), write(To), nl.

% Recursive case: move N disks
move(N, From, To, Aux) :-
    N > 1,
    M is N - 1,
    move(M, From, Aux, To),
    move(1, From, To, _),
    move(M, Aux, To, From).
