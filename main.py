craft_recepies = {
    "аптечка": ("марля","спирт")
}

def craft(inventory: dict, item_crafted: str):
    if item_crafted not in craft_recepies:
        print("No such item in recepies")
        return
    items_needed = craft_recepies[item_crafted]
    hasAll = True
    for item_needed in items_needed:
        if item_needed not in inventory:
            hasAll = False
            break
    # 3. Якщо є
    if hasAll:
        for item_needed in items_needed:
            inventory[item_needed] -= 1
            if inventory[item_needed] <= 0:
                inventory.pop(item_needed)
        if item_crafted in inventory:
            inventory[item_crafted] += 1
        else:
            inventory[item_crafted] = 1
    else:
        print(f"You don't have all the items. Items needed: {items_needed}")
    #   3.1 Вилучити предмети з інвентарю
    #   3.2 Додати предмет крафту до інвентарю
    # 4. Якщо немає - вивести повідомлення


inventory = {
    "батончик": 1,
    "энергетик": 1,
    "аптечка": 1,
    "марля": 1,
    "спирт": 2
}



shop_prices = {
    "энергетик": 8,
    "батончик": 12,
    "марля": 15
}
energy = 50
import random

energy_limit = 100
level = 1
hunger = 50
coins = 20
print("Бот активен!,доступные комманды:stats, train, rest, exit,see inventory,drink,eat,bet,shop,craft ")

while True:
    command = input("Что собираетесь делать?").strip().lower()

    match command:
        case "/bet":
            bet = int(input(f"У тебя {coins} монет. Сколько ставишь? "))
            if bet > coins or bet <= 0:
                print("Нету денег!")
            else:
                dice = random.randint(1, 10)
                print("На кубике выпало:", dice)
                if dice <= 5:
                    coins -= bet
                    print(f"Увы...: {coins}")
                elif dice >= 8:
                    coins += bet
                    print(f"Вы выиграли! {coins}")
                else:
                    print("Ничья!")

        case "craft":
            item = input("Что будете крафтить? ")
            craft(inventory, item)

        case "/shop":
            print("Привет дружище!, в наличии у нас", shop_prices)
            item = input("Что берешь? ").strip().lower()
            if item in shop_prices:
                price = shop_prices[item]
                if coins >= price:
                    coins -= price
                    inventory.append(item)
                    print(f"Спасибо за покупку! монет:{coins}")
                else:
                    print("Не хватает денег")
            else:
                print("Такого товара пока нету")

        case "stats":
            print(f"Твой уровень:{level}, Енергия:{energy}, Насыщенность:{hunger}, Капитал:{coins}")

        case "train":
            if energy >= 15:
                energy -= 15
                level += 1
                print(f"Вы потренировались, уровень повышен! Ваш уровень:{level}")
                print(f"Осталось енергии:{energy}")
            else:
                print("Недостаточно энергии для тренировки!")

        case "see inventory":
            for item in inventory:
                print(f"- {item}")
            if len(inventory) == 0:
                print("- инвентарь пуст")

        case "/drink":
            if "энергетик" in inventory:
                inventory.remove("энергетик")
                energy += 20
                if energy > energy_limit:
                    energy = energy_limit
                print(f"Вы выпили энергетик! Енергия:{energy}")
            else:
                print("энергетик закончился")

        case "/eat":
            if "батончик" in inventory:
                inventory.remove("батончик")
                hunger += 20
                print(f"Вы съели батончик! Насыщенность:{hunger}")
            else:
                print("батончиков нету")

        case "/rest":
            energy += 10
            if energy > energy_limit:
                energy = energy_limit
            print(f"Вы отлично отдохнули! Енергия:{energy}")

        case "/exit":
            print("Закрытие бота")
            break

        case _:
            print("Такого действия еще нету!")
