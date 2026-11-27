#item class
class item:
  def __init__(self, name, value):
    self.name = name
    self.value = value
  def display_stats(self):
    print("name :", self.name)
    print("value :", self.value)
class potion(item):
  def __init__(self, name, value):
    super().__init__(name, value)
  def use(self, player):
    old_hp = player.hp
    player.hp = min(player.max_hp, player.hp + self.value)
    print("HP restored :", player.hp - old_hp)
class attack_boost(item):
  def __init__(self, name, value):
    super().__init__(name,value)
  def use(self, player):
    player.attack += self.value
    print("Attack increased by :", self.value)
class defense_boost(item):
  def __init__(self, name, value):
    super().__init__(name,value)
  def use(self, player):
    player.defense += self.value
    print("Defense increased by :", self.value)
