# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_data.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: rcalzas <rcalzas@student.42madrid.com>      +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/14 18:41:56 by rcalzas            #+#    #+#             #
#   Updated: 2026/12/14 23:03:04 by rcalzas           ###   ########.fr       #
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
		print(self.name, end = ": ")
		print(self.height,"cm", end = ", ")
		print(self.age,"days old")

def main():
	plant1 = Plant("Sunflower", 170.00, 15)
	plant2 = Plant("Tulip", 17, 15)
	plant3 = Plant("Rose", 8, 3)
	print("=== Welcome to my garden ===")
	plant1.show()
	plant2.show()
	plant3.show()
	print("=== End of program ===")
if __name__ == "__main__":
	main()