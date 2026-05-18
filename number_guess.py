import random

def main():
    answer = random.randint(1, 100)
    attempts = 0

    print("=== 数当てゲーム ===")
    print("1～100の数字を当ててください！")

    while True:
        try:
            guess = int(input("\n数字を入力してください: "))
        except ValueError:
            print("数字を入力してください。")
            continue

        if guess < 1 or guess > 100:
            print("1～100の範囲で入力してください。")
            continue

        attempts += 1

        if guess < answer:
            print(f"もっと大きい数字です！")
        elif guess > answer:
            print(f"もっと小さい数字です！")
        else:
            print(f"\n正解！🎉 答えは {answer} でした！")
            print(f"試行回数: {attempts} 回")
            break

if __name__ == "__main__":
    main()
