# You just heard that one of your guests can’t make the 
# dinner, so you need to send out a new set of invitations. You’ll have to think of 
# someone else to invite.
# •	Start with your program from Exercise 3-4 . Add a print statement at the 
# end of your program stating the name of the guest who can’t make it.
# •	Modify your list, replacing the name of the guest who can’t make it with 
# the name of the new person you are inviting.
# •	Print a second set of invitation messages, one for each person who is still 
# in your list.




guests = ["Atatürk", "Fatih", "Adem"]
print("Sayın ve pek değerli"+" "+guests[0]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[1]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[2]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Maalesef"+" "+guests[2]+" "+"hazretleri yemeğimize teşrif edemiyor.")
guests[2] = "Cengiz"
print("Sayın ve pek değerli"+" "+guests[0]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[1]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")
print("Sayın ve pek değerli"+" "+guests[2]+" "+"hazretleri, hanemde bir yemeğe teşrif eder misiniz?")