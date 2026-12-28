import random

craft_recepies = {
    "аптечка": ("марля", "спирт")
}


def show_stats(level: int, energy: int, hunger: int, coins: int):
    print(f"Твой уровень:{level}, Енергия:{energy}, Насыщенность:{hunger}, Капитал:{coins}")


def see_inventory(inventory: dict):
    if len(inventory) == 0:
        print("- инвентарь пуст")
        return

    for item, amount in inventory.items():
        print(f"- {item}: {amount}")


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

    if hasAll:
        for item_needed in items_needed:
            inventory[item_needed] -= 1
            if inventory[item_needed] <= 0:
                inventory.pop(item_needed)
        if item_crafted in inventory:
            inventory[item_crafted] += 1
        else:
            inventory[item_crafted] = 1
        print(f"Вы скрафтили: {item_crafted}!")
    else:
        print(f"Нету нужный предметов,{items_needed}")


inventory = {
    "батончик": 1,
    "энергетик": 1,
    "аптечка": 1,
    "марля": 1,
    "спирт": 1
}

shop_prices = {
    "энергетик": 8,
    "батончик": 12,
    "марля": 15
}

energy = 50
energy_limit = 100
level = 1
hunger = 50
coins = 20

print("Бот активен!,доступные комманды:stats, train, rest, exit,see inventory,drink,eat,bet,shop,craft ")

while True:
    command = input("Что собираетесь делать?").strip().lower()

    match command:
        case "bet":
            bet = int(input(f"У тебя {coins} монет, Сколько ставишь? "))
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
            item = input("Что будете крафтить? ").strip().lower()
            craft(inventory, item)

        case "shop":
            print("Привет дружище!, в наличии у нас", shop_prices)
            item = input("Что берешь?").strip().lower()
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
            show_stats(level, energy, hunger, coins)

        case "train":
            if energy >= 15:
                energy -= 15
                level += 1
                print(f"Вы потренировались, уровень повышен! Ваш уровень:{level}")
                print(f"Осталось енергии:{energy}")
            else:
                print("Недостаточно энергии для тренировки!")

        case "see inventory":
            see_inventory()

        case "drink":
            if "энергетик" in inventory:
                inventory.remove("энергетик")
                energy += 20
                if energy > energy_limit:
                    energy = energy_limit
                print(f"Вы выпили энергетик! Енергия:{energy}")
            else:
                print("энергетик закончился")

        case "eat":
            if "батончик" in inventory:
                inventory.remove("батончик")
                hunger += 20
                print(f"Вы съели батончик! Насыщенность:{hunger}")
            else:
                print("батончиков нету")

        case "rest":
            energy += 10
            if energy > energy_limit:
                energy = energy_limit
            print(f"Вы отлично отдохнули! Енергия:{energy}")

        case "exit":
            print("Закрытие бота")
            break

        case _:
            print("Такого действия еще нету!")
