# Start with the program you wrote for Exercise 6-1 (page 102). 
# Make two new dictionaries representing different people, and store all three 
# dictionaries in a list called people. Loop through your list of people. As you 
# loop through the list, print everything you know about each person.

person_0 = {
    "first_name": "enes",
    "last_name": "özteriş",
    "age": 18,
    "city": "kocaeli",
    "gender": "male",
}

person_1 = {
    "first_name": "mehmet",
    "last_name": "yıldız",
    "age": 21,
    "city": "istanbul",
    "gender": "male",
}

person_2 = {
    "first_name": "ayşe",
    "last_name": "demir",
    "age": 19,
    "city": "ankara",
    "gender": "female",
}

person_3 = {
    "first_name": "burak",
    "last_name": "kaya",
    "age": 22,
    "city": "izmir",
    "gender": "male",
}

person_4 = {
    "first_name": "zeynep",
    "last_name": "güneş",
    "age": 20,
    "city": "antalya",
    "gender": "female",
}

person_5 = {
    "first_name": "ali",
    "last_name": "çelik",
    "age": 24,
    "city": "bursa",
    "gender": "male",
}

person_6 = {
    "first_name": "selin",
    "last_name": "doğan",
    "age": 18,
    "city": "edirne",
    "gender": "female",
}

person_7 = {
    "first_name": "emre",
    "last_name": "şahin",
    "age": 23,
    "city": "trabzon",
    "gender": "male",
}

person_8 = {
    "first_name": "dilara",
    "last_name": "özkan",
    "age": 19,
    "city": "gaziantep",
    "gender": "female",
}

person_9 = {
    "first_name": "yusuf",
    "last_name": "arslan",
    "age": 21,
    "city": "adana",
    "gender": "male",
}

person_10 = {
    "first_name": "meryem",
    "last_name": "aksoy",
    "age": 20,
    "city": "konya",
    "gender": "female",
}

person_11 = {
    "first_name": "can",
    "last_name": "kurt",
    "age": 22,
    "city": "samsun",
    "gender": "male",
}

person_12 = {
    "first_name": "emine",
    "last_name": "aydın",
    "age": 18,
    "city": "kayseri",
    "gender": "female",
}

person_13 = {
    "first_name": "serkan",
    "last_name": "koç",
    "age": 25,
    "city": "eskişehir",
    "gender": "male",
}

person_14 = {
    "first_name": "fatma",
    "last_name": "kara",
    "age": 23,
    "city": "malatya",
    "gender": "female",
}

person_15 = {
    "first_name": "deniz",
    "last_name": "bulut",
    "age": 19,
    "city": "muğla",
    "gender": "male",
}

person_16 = {
    "first_name": "elif",
    "last_name": "çimen",
    "age": 21,
    "city": "mersin",
    "gender": "female",
}

person_17 = {
    "first_name": "ahmet",
    "last_name": "duman",
    "age": 24,
    "city": "kocaeli",
    "gender": "male",
}

person_18 = {
    "first_name": "selma",
    "last_name": "tekin",
    "age": 22,
    "city": "balıkesir",
    "gender": "female",
}

person_19 = {
    "first_name": "kemal",
    "last_name": "erdoğan",
    "age": 26,
    "city": "denizli",
    "gender": "male",
}

people = [person_0,person_1,person_10,person_11,person_12,person_13,person_14,person_15,
person_16,person_17,person_18]


for person in people:
    gender = ""
    if person["gender"] == "female":
        gender = "she"
    else:
        gender = "he"
    print(
        person["first_name"].title()+" "+person["last_name"].title()+
        " is "+str(person["age"])+" years old and "+gender+" is living in "+
        person["city"].title()+"."
    )