import random

print("🎯 欢迎来玩猜数字小游戏！")
print("我心里想了一个 1~100 之间的整数，你来猜猜看吧~")

secret_num = random.randint(1, 100)
guess_count = 0

while True:
    guess_count += 1
    your_input = input(f"\n第 {guess_count} 次猜测，请输入数字：")
    
    if not your_input.isdigit():
        print("❌ 只能输入正经数字哦！")
        continue
    
    guess = int(your_input)

    if guess < secret_num:
        print("📈 猜小啦，往大了试试！")
    elif guess > secret_num:
        print("📉 猜大啦，往小了试试！")
    else:
        print(f"\n🏆 恭喜你！一共猜了 {guess_count} 次，就成功猜对啦！")
        break
