# Now that you know how to loop through a dictionary, clean 
# up the code from Exercise 6-3 (page 102) by replacing your series of print 
# statements with a loop that runs through the dictionary’s keys and values. 
# When you’re sure that your loop works, add five more Python terms to your 
# glossary. When you run your program again, these new words and meanings 
# should automatically be included in the output.
 
glossary = {
    "list": "liste",
    "string": "dize",
    "integer": "tam sayı",
    "float": "ondalıklı sayı",
    "if": "eğer",
    "dictionary": "sözlük",
    "set": "küme",
    "for": "için",
    "else": "değilse",
    "veriable": "değişken",
}

for key, value in glossary.items():
    print(key.title()+", "+value.title())