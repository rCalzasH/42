# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_factory.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: rcalzas <rcalzas@student.42madrid.com>      +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/14 23:01:25 by rcalzas            #+#    #+#             #
#   Updated: 2026/12/14 23:08:19 by rcalzas           ###   ########.fr       #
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
	plant1 = Plant("Sunflower", 170.00, -15)
	plant2 = Plant("Tulip", 17.1, 15)
	plant3 = Plant("Rose", 8.2, 3)
	plant4 = Plant("Dandilion",4.0, 5 )
	plant5 = Plant("White rose", 6, 1)
	print("=== Plant Factory Output ===")
	plant1.show()
	plant2.show()
	plant3.show()
	plant4.show()
	plant5.show()
if __name__ == "__main__":
	main()