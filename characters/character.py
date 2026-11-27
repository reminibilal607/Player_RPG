#la classe mère
class Character:
  def __init__(self,name,hp,attack,defense,level):
    self.name=name
    self.hp=hp
    
    self.max_hp = hp
    self.attack=attack
    self.defense=defense
    self.level=level
  def display_stats(self):
    print("name :", self.name)
    print("hp :", self.hp)
    print("attack :", self.attack)
    print("defense :", self.defense)
    print("level :", self.level)

  #calculate damage
  def attack_target(self, target):
    damage = max(1, self.attack - target.defense)
    target.hp = max(0, target.hp - damage)
    print(self.name, "attacks", target.name)
    print("damage :", damage)
    print(target.name, "HP :", target.hp)
  #Check if a character is alive
  def is_alive(self):
    return self.hp > 0
