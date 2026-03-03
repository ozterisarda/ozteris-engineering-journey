# You just found a bigger dinner table, so now more space is 
# available. Think of three more guests to invite to dinner.
# •	Start with your program from Exercise 3-4 or Exercise 3-5. Add a print 
# statement to the end of your program informing people that you found a 
# bigger dinner table.
# •	Use insert() to add one new guest to the beginning of your list.
# •	Use insert() to add one new guest to the middle of your list.
# •	Use append() to add one new guest to the end of your list.
# •	Print a new set of invitation messages, one for each person in your list.

guests = ["Atatürk", "Fatih", "Adem"]
print("Sayın ve pek değerli"+" "+guests[0]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[1]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[2]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Maalesef"+" "+guests[2]+" "+"hazretleri yemeğimize teşrif edemiyor.")
guests[2] = "Cengiz"
print("Sayın ve pek değerli"+" "+guests[0]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[1]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[2]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Daha büyük bir yemek masası bulduğumuzdan ziyaretçi sayımız artacaktır.")
guests.insert(0, "Timur")
guests.insert(2, "Muhammed")
guests.append("İsa")
print("Sayın ve pek değerli"+" "+guests[0]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[1]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[2]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[3]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[4]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[5]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")

