

#Age sorting

Person = [
    {"name": "Mohan", "age": 40},
    {"name": "Dhanwanth", "age": 7},
    {"name": "Vaishali", "age": 30},
    {"name": "Hiriyaan", "age": 5}
]

Adult = list(filter(lambda x: x["age"] >= 18, Person))
print(Adult)

Kids = list(filter(lambda x: x["age"] < 18, Person))
print(Kids)

#Product of all numbers in a list

# from functools import reduce 



# numbers = [1, 2, 3, 4, 5]
# result = reduce(lambda x, y: x * y, numbers)
# print(result)  # Output: 120


To find even numbers in a list 

List = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = list(filter(lambda x : x%2 == 0, List))
print(even)

To find integers in a list

List = ["A", 3, 5, 7, "b", "c"]
integers = list(filter(lambda x: type(x) == int, List))
print(integers)

Extract Date

extract_date = lambda x: x.split("-")[0] + "-" + x.split("-")[1] + "-" + x.split("-")[2]
print(extract_date("2023-10-05"))