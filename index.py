#x = 1
#y = 2
#temp = x
#x = y
#y = temp
#print(x)  # 2
#print(y)  # 1
#b = ':'
#c = ')'
#s1 = b + 2*c
#f = 'a'

#text = input("choose a verb: ")
#print('i can',text,'better than you')

#secret = 5
#guess = int(input('please guess a number: '))
#print(secret==guess)

#secret = 5
#guess = int(input("guess a number: "))
#if guess > secret:
 #   print("too high")

#elif guess < secret:
  #  print("too low")

#else:
 #   print("Correct!")

#where = input("Go left or right?")
#while where == "right":
  #  where = input("Go left or right?")
 #   print("You got out!")

#i = 1
#while i < 6:
  #  print(i)
 #   i +=1

# mysum = 0
# for i in range(5, 11, 2):
#     mysum += i
#     if mysum == 5:
#         break
#     mysum += 1

# print(mysum)

even_num = 0
for i in range(100):
    if i%2==0:
        even_num += 1
print(even_num)