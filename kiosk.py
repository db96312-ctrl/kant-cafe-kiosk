# 카페 키오스크 만들기
# TODO를 1번부터 순서대로 채워 보세요. 자세한 설명은 README.md에 있습니다.

menus = [
    {"id": 1, "name": "아메리카노", "price": 3000},
    {"id": 2, "name": "라떼", "price": 4500},
    {"id": 3, "name": "쿠키", "price": 2500},
    {"id": 4, "name": "케이크", "price": 6500},
]

cart = []  # 주문 내역을 담을 리스트

print("=== 카페 키오스크 ===")

# TODO 1. for문으로 menus를 돌면서 메뉴판을 출력하세요.
for menu in menus:
    print(f"{menu['id']}. {menu['name']}. {menu['price']}")

print("0. 결제하기")

while True:
    choice = int(input("메뉴 번호: "))

    # TODO 2. choice가 0이면 반복문을 종료하세요.
    if choice == 0: break

    # TODO 3. for문과 if문으로 choice와 id가 같은 메뉴를 찾아 selected에 저장하세요.
    selected = None
    for menu in menus:
        if menu["id"] == choice:
            selected = menu["id"]

    # TODO 4. 메뉴를 찾지 못했다면 "없는 메뉴입니다. 다시 선택해주세요."를 출력하고
    #         메뉴 번호 입력으로 돌아가세요. (힌트: continue)
    if selected is None:
        print("없는 메뉴입니다. 다시 선택해주세요.")
        continue

    # TODO 5. 수량을 입력받으세요.
    #         1보다 작으면 "수량은 1개 이상이어야 합니다."를 출력하고
    #         메뉴 번호 입력으로 돌아가세요.
    qty = int(input("수량: "))
    if qty < 1:
        print("수량은 1개 이상이어야 합니다.")
        continue

    # TODO 6. 메뉴 이름, 가격, 수량을 딕셔너리로 만들어 cart에 추가하세요.
    #         (힌트: cart.append({"name": ..., "price": ..., "count": ...}))
    cart.append({"name": menus[selected-1]["name"], "price": menus[selected-1]["price"], "count": qty})



# TODO 7. cart가 비어 있으면 "주문 내역이 없습니다."를 출력하세요.
#         비어 있지 않으면 for문으로 영수증을 출력하면서 합계를 계산하세요.
# '메뉴명'은 왼쪽 정렬(12칸), '단가', '수량', '금액'은 오른쪽 정렬합니다.
if not cart:
    print("주문 내역이 없습니다.")
else:
    print("=" * 35)
    print(f"{'메뉴명':<12}{'단가':>6}{'수량':>6}{'금액':>9}")
    print("-" * 35)
    total_receipt_amount = 0
for item in cart:
    name = item["name"]
    price = int(item["price"])
    count = int(item["count"])
    subtotal = price * count
    total_receipt_amount += subtotal
    print(f"{name:<12}{price:>6,}{count:>6}{subtotal:>9,}")
print(f"{'합계 금액':<12}{total_receipt_amount:>21,}원")
print("=" * 35)    
    
        



# TODO 8. 합계가 10,000원 이상이면 10% 할인한 뒤 결제 금액을 출력하세요.
if total_receipt_amount >= 10000:
    discount = int(total_receipt_amount * 0.1)
    final_amount = total_receipt_amount - discount
    print(f"{'할인금액(10%할인)':<12}{final_amount:>21}원")
    print("=" * 35)    