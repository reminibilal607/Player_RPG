from characters.character import Character

#monster class
class monster(Character):
  def __init__(self, name, hp, attack, defense, level, xp_reward):
    super().__init__(name,hp,attack,defense,level)
    self.xp_reward = xp_reward
  def display_stats(self):
    super().display_stats()
    print("xp_reward :", self.xp_reward)
