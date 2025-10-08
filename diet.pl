food(apple,sweet).
food(carrot,savory).
food(fish,savory).
food(banana,sweet).
disease(heart,[apple,fish]).
disease(diabetes,[carrot,fish]).
suggest_plan(Disease,Diet):-
  disease(Disease,Diet).
