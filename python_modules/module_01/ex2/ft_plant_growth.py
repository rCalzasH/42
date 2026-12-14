# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_growth.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: rcalzas <rcalzas@student.42madrid.com>      +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/14 19:36:28 by rcalzas            #+#    #+#             #
#   Updated: 2026/12/14 22:56:28 by rcalzas           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

class Plant:
	#name
	#height (cm)
	#age (days)
	def __init__(self, name: str, height: float, days: int):
		self.name = name
		self.height = height
		self.age = days
	#@brief: this method displays all the information in about the plant
	def show(self):
		print(f"{self.name}: {self.height:.2f} cm, {self.age} days old")
	
	def add_days(self, more_days: int):
		self.age += more_days
	
	def grow(self, more_height: float):
		self.height += more_height
	
	def simulate_growth(self, periodic_growth: float, limit_days: int):
		i : int
		i = 1
		while (i <= limit_days):
			print("=== Day ", i, " ===")
			self.grow(periodic_growth)
			self.add_days(1)
			self.show()
			i+=1
def main():
	
	rose = Plant("Rose", 25.00, 30)
	print("=== Garden plant growth ===")
	rose.simulate_growth(0.8, 7);
	total_growth = 0.8*7
	print(f"Growth this week: {total_growth:.2f}")

if __name__ == "__main__":
	main()