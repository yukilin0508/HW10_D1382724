def select_clicks(raw_clicks, min_clicks=10):
    stripped = map(lambda text: text.strip(), raw_clicks)
    nonempty = filter(None, stripped)
    numbers = list(map(int, nonempty))
    qualified = list(filter(lambda number: number >= min_clicks, numbers))
    return numbers, qualified


student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

raw_clicks = [str(10 + a), "0", "", " " + str(5 + b) + " ",
              "   ", str(15 + c), str(5 + b)]
min_clicks = 5 + b
numbers, qualified = select_clicks(raw_clicks, min_clicks=min_clicks)

print("學號：", student_id, sep="")
print("點擊門檻：", min_clicks, sep="")
print("清理結果：", numbers, sep="")
print("合格結果：", qualified, sep="")
print("合格筆數：", len(qualified), sep="")
print("合格合計：", sum(qualified), sep="")

ranked = sorted(qualified, reverse=True)
for rank, clicks in enumerate(ranked, start=1):
    print(f"第{rank}名：{clicks}次")

_, no_matches = select_clicks(raw_clicks, min_clicks=100)
print("門檻100合格結果：", no_matches, sep="")
print("門檻100合格筆數：", len(no_matches), sep="")
print("門檻100合格合計：", sum(no_matches), sep="")
if not no_matches:
    print("無符合門檻的素材")
