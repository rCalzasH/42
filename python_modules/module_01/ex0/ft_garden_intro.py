# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_garden_intro.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: rcalzas <rcalzas@student.42madrid.com>      +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/14 18:17:31 by rcalzas            #+#    #+#             #
#   Updated: 2026/12/14 18:37:16 by rcalzas           ###   ########.fr       #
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
		print("Plant:",self.name)
		print("Height: ", self.height,"cm")
		print("Age: ", self.age, " days")

def main():
	print("=== Welcome to my garden ===")
	rose: Plant = Plant("rose", 25.00, 15)
	rose.show()
	print("=== End of program ===")

if __name__ == "__main__":
	main()
