from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")
        
    
    def display_puzzle(self):
        print("\n===== CIPHER TERMINAL =====")
        print("\n Decode the encrypted message: ")
        print(" QJTBZ ")
        print("\n Hint: Move each letter one position ")
        print(" backward in the alphabet. ")

   
    def check_answer(self, user_answer):

        if self.get_status() or self.is_locked_out():
            return False

        try:
            user_answer = int(user_answer.strip())

        except ValueError:
            print("Invalid input! Please enter a number.")
            return False

        if self.is_correct(user_answer):
            self.mark_solved()
            return True

        else:
            self.record_attempt()
            return False
