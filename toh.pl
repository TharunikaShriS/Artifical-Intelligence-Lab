move(1,Source,Destination,_):-
  write('move top disk from'),
  write(Source),
  write('to'),
  write(Destination),
  nl.
move(N,Source,Destination,Auxillary):-
  N>1,
  M is N-1,
  move(M,Source,Auxillary,Destination),
  move(1,Souce,Destination,_),
  move(M,Auxillary,Destination,Source).
