bird(ostrich,cannot_fly).
bird(crow,can_fly).
bird(sparrow,can_fly).
bird(kiwi,cannot_fly).
can_fly(bird):-
  bird(Bird,can_fly).