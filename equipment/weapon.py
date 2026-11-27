# weapon class
class weapon:
  def __init__(self, name, damage):
    self.name = name
    self.damage = damage
  def display_stats(self):
    print("name :", self.name)
    print("damage :", self.damage)
