from characters.monster import monster

#boss class
class boss(monster):
  def __init__(self, name, hp ,attack, defense, level, xp_reward):
    super().__init__(name, hp, attack, defense, level, xp_reward)
  def display_stats(self):
    super().display_stats()
