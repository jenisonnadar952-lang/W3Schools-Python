#Add () method:

#Add items
thisset = {"apple", "banana", "cherry"}
thisset.add("orange")
print(thisset)

#Update() method:

#Add sets
tropical = {"pineapple", "mango", "papaya"}
games = {"chess", "ludo", "sudoko"}
tropical.update(games)
print(tropical)

#Add any iterable
videogames = {"GTA6", "RDR2", "God Of War"}
boardgames = ["chess", "sudoko", "ludo"]
videogames.update(boardgames)
print(videogames)
