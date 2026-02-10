# tuples basic

myTupple = (85, 52, 94)
studenttuple = ("sumit", "subhojit", "ishhan", "sumit")

# studenttuple[1] = "sumit"  tuples are immuntable/not changeable
print(studenttuple[2])
print(type(studenttuple))

#empty tuples
emptyTuples = ()
print(type(emptyTuples))

#single tuples i mean
singletuple = (1)
print(type(singletuple))  # these class type is integar because we put just value (1) not (1,) that's why tje class type is integer.

singleTuple = (1,)
print(type(singleTuple))

# tuples methods
print(studenttuple.count("sumit"))
print(studenttuple.index("sumit"))