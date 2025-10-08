teaches(john,math).
teaches(sia,science).
teaches(lata,english).
teaches(sonia,art).
takes(mave,art).
takes(singh,math).
takes(olivia,science).
takes(tara,english).
taking(Teacher,Subject):-
  teaches(Teacher,Subject).
studying(Subject,Student):-
  takes(Student,Subject).

