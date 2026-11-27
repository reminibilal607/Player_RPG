class Map:
  def __init__(self):
    self.rows = 5
    self.cols = 5
    self.grid = [["F" for j in range(self.cols)] for i in range(self.rows)]
    self.grid[0][0] = "S"
    self.grid[4][4] = "B"
    self.player_row = 0
    self.player_col = 0

  def display_map(self):
    print("\n========== WORLD MAP ==========")
    for i in range(self.rows):
      for j in range(self.cols):
        if i == self.player_row and j == self.player_col:
          print("[P]", end=" ")
        else:
          print("[" + self.grid[i][j] + "]", end=" ")
      print()

  # Player movement
  def move(self, direction):
    new_row = self.player_row
    new_col = self.player_col
    if direction == "North":
      new_row -= 1
    elif direction == "South":
      new_row += 1
    elif direction == "West":
      new_col -= 1
    elif direction == "East":
      new_col += 1
    else:
        print("Invalid direction!")
        return False
    if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
      self.player_row = new_row
      self.player_col = new_col
      print("You turned :", direction)
      return True
    else:
      print("Invalid move!")
      return False

  # Choose direction
  def choose_direction(self):
    print("\nChoose your direction:")
    print("1 - North")
    print("2 - South")
    print("3 - East")
    print("4 - West")
    choice = input("Your choice: ")

    if choice == "1":
        return self.move("North")

    elif choice == "2":
        return self.move("South")

    elif choice == "3":
        return self.move("East")

    elif choice == "4":
        return self.move("West")

    else:
        print("Invalid choice!")
        return False
