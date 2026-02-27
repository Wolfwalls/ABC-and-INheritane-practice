from abc import ABC, abstractmethod

class Game(ABC):
    @property
    def title(self):
        return self._title
    
    @title.setter
    def title(self, t):
        self._title = t

    @property
    def description(self):
        return self._description
    
    @description.setter
    def description(self, d):
        self._description = d
   

    @abstractmethod
    def play_game():
        pass

    @abstractmethod
    def handle_options():
        pass

class OnlineGame(Game):
    def __init__(self, title = "THEGAME: multiplayer edition", description = "it's THEGAME but multiplayer this time"):
        self.title = title
        self.description = description

    def linkToLeaderboard(self):
        print("                              ____")
        print("  construction            \\  i | o|")
        print("  construction            |>#######")
        print("                          /(_______)")
        print("Leaderboard Under Construction")

    def sendChatMessagge(self):
        message = input("Write a message >")
        print(f"Sending {message}")

    def play_game(self):
        print("Connecting to servers")

    def handle_options(self):
        OnlineGame.linkToLeaderboard()
        OnlineGame.sendChatMessagge()


class LocalGame(Game):
    def __init__(self, title = "THEGAME", description = "The original version of THEGAME found at a haunted yard sale"):
        self.title = title
        self.description = description
    
    def save_game(self):
        print("Saving Game")

    def highscore(self):
        print("                              ____")
        print("  construction            \\  i | o|")
        print("  construction            |>#######")
        print("                          /(_______)")
        print("Highscore Under Construction")

    def play_game(self):
        print("Starting local game")

    def handle_options(self):
            LocalGame.save_game()
            LocalGame.highscore()

def main():
    ongame = OnlineGame("THEGAME: multiplayer edition", "it's THEGAME but multiplayer this time")
    logame = LocalGame("THEGAME", "The original version of THEGAME found at a haunted yard sale")

    game_choice = input(f"Would you like to play {ongame.title}(O) or {logame.title}(L) game (q to quit): ").upper()
    if game_choice == "O":
        ongame.play_game()

    elif game_choice == "L": 
        logame.play_game()

    elif game_choice == "Q":
        print("Buh-bye")
        exit()
    else:
        print("I don't know what to do with that, so away you go.")
        exit()









if __name__ == "__main__":
    main()