# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_security.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: rcalzas <rcalzas@student.42madrid.com>      +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/14 23:09:02 by rcalzas            #+#    #+#             #
#   Updated: 2026/12/14 23:32:34 by rcalzas           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class Plant:
	def __init__(self, name: str, height: float, days: int) -> None:
		self._name = name
		self._height = 0.0
		self._age = 0
		self.set_height(height)
		self.set_age(days)

	def show(self) -> None:
		print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

	def set_height(self, new_height: float) -> bool:
		if new_height < 0:
			print(f"{self._name}: Error, height can't be negative")
			return False
		self._height = new_height
		return True

	def set_age(self, new_age: int) -> bool:
		if new_age < 0:
			print(f"{self._name}: Error, age can't be negative")
			return False
		self._age = new_age
		return True

	def get_name(self) -> str:
		return self._name

	def get_height(self) -> float:
		return self._height

	def get_age(self) -> int:
		return self._age

	def simulate_growth(self, periodic_growth: float, limit_days: int) -> None:
		for day in range(1, limit_days + 1):
			print(f"=== Day {day} ===")
			self.set_height(self._height + periodic_growth)
			self.set_age(self._age + 1)
			self.show()

def main() -> None:
	print("=== Garden Security System ===")
	rose = Plant("Rose", 15.0, 10)
	print("Plant created: ", end="")
	rose.show()
	print()

	if rose.set_height(25):
		print(f"Height updated: {25}cm")
	if rose.set_age(30):
		print(f"Age updated: {30} days")
	print()

	if not rose.set_height(-5):
		print("Height update rejected")
	if not rose.set_age(-3):
		print("Age update rejected")
	print()

	print("Current state: ", end="")
	rose.show()


if __name__ == "__main__":
	main()
