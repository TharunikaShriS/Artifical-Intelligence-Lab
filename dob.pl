dob(senthil,date(1975,3,5)).
dob(vidhya,date(1986,12,14)).
dob(tharunika,date(23,1,2007)).
lookup(Name,Dob):-
  dob(Name,Dob).