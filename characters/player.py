from characters.character import Character
from equipment.weapon import weapon

#Player class
class player(Character):
  def __init__(self,name,hp,attack,defense,level):
    super().__init__(name,hp,attack,defense,level)

    self.xp = 0
    self.xp_required = 100 * self.level
    self.inventory = []
    self.weapons = [weapon("Knife", 5)]
    self.equipped_weapon = self.weapons[0]
  def display_stats(self):
    super().display_stats()
    print("xp :", self.xp)
    print("inventory :")
    self.show_inventory()
    print("weapons :")
    for w in self.weapons:
        w.display_stats()
  #add item
  def add_item(self, item):
    self.inventory.append(item)
  #show inventory
  def show_inventory(self):
    if len(self.inventory) == 0:
      print("Inventory is empty")
    else:
      for i in range(len(self.inventory)):
        print(i + 1, "-", self.inventory[i].name)
  # use an item
  def use_item(self, index):
    if 0 <= index < len(self.inventory):
      item = self.inventory[index]
      item.use(self)
      self.inventory.pop(index)
      return True
    else:
      print("Invalid item")
      return False
  #calculate damage with weapons
  def attack_target(self, target):
    damage = max(1, self.attack + self.equipped_weapon.damage - target.defense)
    target.hp = max(0, target.hp - damage)
    print(self.name, "attacks", target.name)
    print("Weapon :", self.equipped_weapon.name)
    print("damage :", damage)
    print(target.name, "HP :", target.hp)
  #add a weapon
  def add_weapon(self, weapon):
    self.weapons.append(weapon)
    print(weapon.name, "added to inventory")
  #equip a weapon
  def equip_weapon(self, index):
    if 0 <= index < len(self.weapons):
      self.equipped_weapon = self.weapons[index]
      print("Equipped weapon :", self.equipped_weapon.name)
    else : 
      print("Invalid weapon")
  #gain xp
  def gain_xp(self, amount):
    self.xp += amount
    print("XP gained :", amount)
    while self.xp >= self.xp_required:
      self.xp -= self.xp_required
      self.level_up()
# level up
  def level_up(self):
    self.level += 1
    self.max_hp += 20
    self.attack += 5
    self.defense += 3

    self.hp = self.max_hp
    self.xp_required = 100 * self.level

    print("Level Up!")
    print("New level :", self.level)
    print("Maximum HP :", self.max_hp)
    print("Attack :", self.attack)
    print("Defense :", self.defense)
