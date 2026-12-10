/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_int_putptr.c                                    :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: rcalzas <rcalzas@student.42madrid.com>     +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/17 11:08:39 by rcalzas           #+#    #+#             */
/*   Updated: 2026/12/10 13:29:46 by rcalzas          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_printf.h"

static int	ft_ptr_len(uintptr_t num)
{
	int	len;

	len = 0;
	while (num != 0)
	{
		len++;
		num = num / 16;
	}
	return (len);
}

void	ft_put_ptr(uintptr_t num, int fd)
{
	if (num >= 16)
	{
		ft_put_ptr(num / 16, fd);
		ft_put_ptr(num % 16, fd);
	}
	else
	{
		if (num <= 9)
			ft_int_putchar((num + '0'), fd);
		else
			ft_int_putchar((num - 10 + 'a'), fd);
	}
}

int	ft_print_ptr(uintptr_t ptr, int fd)
{
	int	lenght;

	lenght = 0;
	if (ptr == 0)
		return (ft_int_putstr("(nil)", fd));
	lenght += write(fd, "0x", 2);
	ft_put_ptr(ptr, fd);
	lenght += ft_ptr_len(ptr);
	return (lenght);
}
