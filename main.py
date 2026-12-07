inventory = ["батончик", "энергетик"]
energy = 50
energy_limit = 100
level = 1
hunger = 50
coins = 20

print("Бот активен!,доступные комманды:/stats, /train, /rest, /exit,/see inventory,/drink,/eat,/bet ")

while True:
  command = input("Что собираетесь делать?")

  import random

  if command == "/bet":
    bet = int(input(f"У тебя {coins} монет. Сколько ставишь? "))
    if bet > coins:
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

  elif command == "/stats":
    print(f"Твой уровень:{level}, Енергия:{energy}, Насыщенность:{hunger}, Капитал:{coins}")
  elif command == "/train":
    if energy >= 15:
      energy -= 15
      level += 1
      print(f"Вы потренировались,уровень повышен! Ваш уровень:{level}")
      print(f"Осталось енергии:{energy}")
  elif command == "/see inventory":
    for item in inventory:
      print(f"- {item}")
    if len(inventory) == 0:
      print(f"- инвентарь пуст")
  elif command == "/drink":
    if "энергетик" in inventory:
      inventory.remove("энергетик")
      energy += 20
      print(f"Вы выпили энергетик! Енергия:{energy}")
    else:
      print("энергетик закончился")
  elif command == "/eat":
    if "батончик" in inventory:
      inventory.remove("батончик")
      hunger += 20
      print(f"Вы сьели батончик! Насыщенность:{hunger}")
    else:
      print("батончиков нету")
  elif command == "/rest":
    energy += 10
    if energy > energy_limit:
       energy = energy_limit
    print(f"Вы отлично отдохнули! Енергия:{energy}")
  elif command == "/exit":
    print("Закрытие бота")
    break
  else:
    print("Такого действия еще нету!")
