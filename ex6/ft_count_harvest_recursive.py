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

def ft_count_harvest_recursive() -> None:
    def count(day: int, days: int) -> None:
        if (day > days):
            print("Harvest time!")
            return
        print(f"Day {day}")
        count(day + 1, days)

    days = int(input("Days until harvest: "))
    count(1, days)
