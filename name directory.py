def person_lister(f):
    def inner(people):
        people.sort(key=lambda x: int(x[2]))   # sort by age
        return [f(person) for person in people]          # send each person to name_format
    return inner


@person_lister
def name_format(person):
    if person[3] == 'M':
        return "Mr. " + person[0] + " " + person[1]
    else:
        return "Ms. " + person[0] + " " + person[1]


n = int(input("enter number of people:"))
people=[]
for i in range(n):
    data=input("enter first last age gender:").split()
    people.append(data)

result=name_format(people)

print("\nSorted Names:\n")
for name in result:
    print(name)
