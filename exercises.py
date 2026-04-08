
class Game:
	def __init__(self):
		self.stats = {'X': 0, 'O': 0, 'ties': 0}
		self.reset_game()

	def reset_game(self):
		self.turn = 'X'  # 'X' always starts
		self.tie = False
		self.winner = None
		self.board = {
			'a1': None, 'b1': None, 'c1': None,
			'a2': None, 'b2': None, 'c2': None,
			'a3': None, 'b3': None, 'c3': None,
		}

	def play_game(self):
		print("Welcome to Tic-Tac-Toe! Let's play!")
		while True:
			self.reset_game()
			while not self.winner and not self.tie:
				self.render()
				self.get_move()
				self.check_for_winner()
				self.check_for_tie()
				if not self.winner and not self.tie:
					self.switch_turn()
			self.render()
			# Update stats
			if self.winner:
				self.stats[self.winner] += 1
			elif self.tie:
				self.stats['ties'] += 1
			self.print_stats()
			# Ask to play again
			again = input("Would you like to play again? (y/n): ").strip().lower()
			if again != 'y':
				print("Thanks for playing!")
				break

	def print_stats(self):
		print(f"\nScoreboard: X Wins: {self.stats['X']} | O Wins: {self.stats['O']} | Ties: {self.stats['ties']}\n")

	def print_board(self):
		b = self.board
		print(f"""
		A   B   C
	1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
		----------
	2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
		----------
	3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
  """)

	def print_message(self):
		if self.tie:
			print("Tie game!")
		elif self.winner:
			print(f"{self.winner} wins the game!")
		else:
			print(f"It's player {self.turn}'s turn!")

	def render(self):
		self.print_board()
		self.print_message()

	def get_move(self):
		while True:
			move = input("Enter a valid move (example: A1): ").lower()
			if move in self.board:
				if self.board[move] is None:
					self.board[move] = self.turn
					break
				else:
					print("That space is already taken. Try again!")
			else:
				print("Invalid input. Please enter a valid board position like A1, B2, etc.")

	def check_for_winner(self):
		b = self.board
		combos = [
			['a1', 'b1', 'c1'],  # Row 1
			['a2', 'b2', 'c2'],  # Row 2
			['a3', 'b3', 'c3'],  # Row 3
			['a1', 'a2', 'a3'],  # Col 1
			['b1', 'b2', 'b3'],  # Col 2
			['c1', 'c2', 'c3'],  # Col 3
			['a1', 'b2', 'c3'],  # Diagonal
			['c1', 'b2', 'a3'],  # Diagonal
		]
		for combo in combos:
			if b[combo[0]] and b[combo[0]] == b[combo[1]] == b[combo[2]]:
				self.winner = b[combo[0]]
				break

	def check_for_tie(self):
		if all(v is not None for v in self.board.values()) and not self.winner:
			self.tie = True

	def switch_turn(self):
		self.turn = {'X': 'O', 'O': 'X'}[self.turn]
