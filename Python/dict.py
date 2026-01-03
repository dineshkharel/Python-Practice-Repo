marks={
    "Snake":-1,
    "Rock":0,
    "Scissor":1
}

print(marks,type(marks))
print(marks.items())#returns a tuple of dictionary
print(marks.keys())
print(marks.values())
marks.update({"Snake":-2, "Paru": 2,"Dinesh":"hero"})
print(marks)