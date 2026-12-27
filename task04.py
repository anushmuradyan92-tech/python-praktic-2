product = input("введите названия товара: ")
price = int(input("ведвите цену товара: "))
quantity = int(input("введите каличество: "))
paid = int(input("введите сумму покупателя: "))

total = price * quantity
change = paid - total

print()
print("========= чек =========")
print(f"товар: {product}")
print(f"количество: {quantity}")
print(f"стоимость: {total} руб.")
print(f"получено: {paid} руб.") 
print(f"сдача: {change} руб.")  
                