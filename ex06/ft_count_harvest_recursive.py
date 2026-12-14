# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: baantoin <baantoin@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/14 09:47:47 by baantoin          #+#    #+#              #
#    Updated: 2026/12/14 09:47:48 by baantoin         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_recursive():
    def count(day, end):
        if (day > end):
            print("Harvest time!")
            return
        print(f"Day {day}")
        count(day + 1, end)

    days = int(input("Days until harvest: "))
    count(1, days)

ft_count_harvest_recursive()
