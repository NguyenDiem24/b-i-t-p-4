import random
num_win = 0
num_lose = 0
money = 100
while True:
    print('Computer thinks a number from 1 to 100')
    comp_number = random.randint(1, 100)
    level = int(input("choose level [1,2,3]:"))
    times = 10 if level == 1 else 5 if level == 2 else 3
    for time in range(times):
        your_num = int(input("enter your guessing number #" + str(time +1) + ":"))
        if your_num == comp_number:
            num_win += 1
            money += 5
            print("you are genius!!!")
            break
        else:
            if your_num < comp_number:
                print ("too low!")
            else:
                print ("too high!")
        if time + 1 >= times:
            num_lose += 1
            money -= 5
            print("_______________")
            print("game over!")
            break
    print("_____________________")
    print(f"you won {num_win} out of {times} times")
    print(f"you lose {num_lose} out of {time} times")
    print(f"your current money is {money}")
    if money == 0:
        print("runs out of money")
        break
    cont= input("dare to you to play [y/n]:")
    if cont == "n" or cont == "N":
        break

