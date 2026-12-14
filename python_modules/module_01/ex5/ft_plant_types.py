# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_types.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: rcalzas <rcalzas@student.42madrid.com>      +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/14 23:35:44 by rcalzas            #+#    #+#             #
#   Updated: 2026/12/14 23:36:44 by rcalzas           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class Plant:
	def __init__(self, name: str, height: float, age: int) -> None:
		self._name = name
		self._height = 0.0
		self._age = 0
		self.set_height(height)
		self.set_age(age)

	def show(self) -> None:
		print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

	def set_height(self, new_height: float) -> None:
		if new_height < 0:
			print(f"{self._name}: Error, height can't be negative")
			return
		self._height = new_height

	def set_age(self, new_age: int) -> None:
		if new_age < 0:
			print(f"{self._name}: Error, age can't be negative")
			return
		self._age = new_age

	def grow(self, amount: float) -> None:
		self.set_height(self._height + amount)

	def age_one_day(self) -> None:
		self.set_age(self._age + 1)

	def simulate_growth(self, periodic_growth: float,
						limit_days: int) -> None:
		for _ in range(limit_days):
			self.grow(periodic_growth)
			self.age_one_day()


class Flower(Plant):
	def __init__(self, name: str, height: float, age: int,
				 color: str) -> None:
		super().__init__(name, height, age)
		self._color = color
		self._bloomed = False

	def bloom(self) -> None:
		self._bloomed = True

	def show(self) -> None:
		super().show()
		print(f" Color: {self._color}")
		if self._bloomed:
			print(f" {self._name} is blooming beautifully!")
		else:
			print(f" {self._name} has not bloomed yet")


class Tree(Plant):
	def __init__(self, name: str, height: float, age: int,
				 trunk_diameter: float) -> None:
		super().__init__(name, height, age)
		self._trunk_diameter = trunk_diameter

	def produce_shade(self) -> None:
		print(f"Tree {self._name} now produces a shade of "
			  f"{self._height:.1f}cm long and "
			  f"{self._trunk_diameter:.1f}cm wide.")

	def show(self) -> None:
		super().show()
		print(f" Trunk diameter: {self._trunk_diameter:.1f}cm")


class Vegetable(Plant):
	def __init__(self, name: str, height: float, age: int,
				 harvest_season: str) -> None:
		super().__init__(name, height, age)
		self._harvest_season = harvest_season
		self._nutritional_value = 0

	def age_one_day(self) -> None:
		super().age_one_day()
		self._nutritional_value += 1

	def show(self) -> None:
		super().show()
		print(f" Harvest season: {self._harvest_season}")
		print(f" Nutritional value: {self._nutritional_value}")


def main() -> None:
	print("=== Garden Plant Types ===")
	print("=== Flower")
	rose = Flower("Rose", 15.0, 10, "red")
	rose.show()
	print("[asking the rose to bloom]")
	rose.bloom()
	rose.show()

	print()
	print("=== Tree")
	oak = Tree("Oak", 200.0, 365, 5.0)
	oak.show()
	print("[asking the oak to produce shade]")
	oak.produce_shade()

	print()
	print("=== Vegetable")
	tomato = Vegetable("Tomato", 5.0, 10, "April")
	tomato.show()
	print("[make tomato grow and age for 20 days]")
	tomato.simulate_growth(2.1, 20)
	tomato.show()


if __name__ == "__main__":
	main()