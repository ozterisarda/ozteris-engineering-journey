# You just found out that your new dinner table won’t 
# arrive in time for the dinner, and you have space for only two guests.
# •	Start with your program from Exercise 3-6. Add a new line that prints a 
# message saying that you can invite only two people for dinner.
# •	Use pop() to remove guests from your list one at a time until only two 
# names remain in your list. Each time you pop a name from your list, print 
# a message to that person letting them know you’re sorry you can’t invite 
# them to dinner.
# •	Print a message to each of the two people still on your list, letting them 
# know they’re still invited.
# •	Use del to remove the last two names from your list, so you have an empty 
# list. Print your list to make sure you actually have an empty list at the end 
# of your program.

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
print("Değerli misafirlerimiz üzülerek sadece 2 kişiyi yemek masasında ağırlayabileceğimizi ifade ediyoruz.")
dg1 = guests.pop()
print("Sayın"+" "+dg1+" "+"üzülerek sizi davet edemeyeceğimizi söylemek zorundayım.")
dg1 = guests.pop()
print("Sayın"+" "+dg1+" "+"üzülerek sizi davet edemeyeceğimizi söylemek zorundayım.")
dg1 = guests.pop()
print("Sayın"+" "+dg1+" "+"üzülerek sizi davet edemeyeceğimizi söylemek zorundayım.")
dg1 = guests.pop()
print("Sayın"+" "+dg1+" "+"üzülerek sizi davet edemeyeceğimizi söylemek zorundayım.")
print("Sayın"+" "+guests[0]+" "+"ve"+" "+guests[1]+" "+"sizlerin hala davetli olduğunu belirtmekten memnuniyet duyuyor ve yemeğe bekliyoruz.")
del guests[0]
del guests[0]
print(guests)