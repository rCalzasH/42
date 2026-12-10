# **************************************************************************** #
#                                                                              #
#                                                          :::      ::::::::   #
#   Makefile                                             :+:      :+:    :+:   #
#                                                      +:+ +:+         +:+     #
#   By: rcalzas <rcalzas@student.42madrid.com>       +#+  +:+       +#+        #
#                                                  +#+#+#+#+#+   +#+           #
#   Created: 2026/09/11 10:53:49 by rcalzas             #+#    #+#             #
#   Updated: 2026/12/02 11:40:58 by rcalzas            ###   ########.fr       #
#                                                                              #
# **************************************************************************** #

# name of library
NAME = libft.a

# compiler and flags (-I lets files in ft_printf/ find libft.h)
CC = cc
CFLAGS = -Wall -Wextra -Werror -I. -Ift_printf

AR = ar rcs
RM = rm -f

# libft sources (flat)
SRC = ft_atoi.c \
      ft_bzero.c \
      ft_calloc.c \
      ft_isalnum.c \
      ft_isalpha.c \
      ft_isascii.c \
      ft_isdigit.c \
      ft_isprint.c \
      ft_itoa.c \
      ft_lstadd_back.c \
      ft_lstadd_front.c \
      ft_lstclear.c \
      ft_lstdelone.c \
      ft_lstiter.c \
      ft_lstlast.c \
      ft_lstmap.c \
      ft_lstnew.c \
      ft_lstsize.c \
      ft_memchr.c \
      ft_memcmp.c \
      ft_memcpy.c \
      ft_memmove.c \
      ft_memset.c \
      ft_putchar_fd.c \
      ft_putendl_fd.c \
      ft_putnbr_fd.c \
      ft_putstr_fd.c \
      ft_split.c \
      ft_strchr.c \
      ft_strdup.c \
      ft_striteri.c \
      ft_strjoin.c \
      ft_strlcat.c \
      ft_strlcpy.c \
      ft_strlen.c \
      ft_strmapi.c \
      ft_strncmp.c \
      ft_strnstr.c \
      ft_strrchr.c \
      ft_strtrim.c \
      ft_substr.c \
      ft_tolower.c \
      ft_toupper.c

# ft_printf sources (in their own folder)
PRINTF_DIR = ft_printf
PRINTF_SRC = $(PRINTF_DIR)/ft_printf.c \
             $(PRINTF_DIR)/ft_int_convert_hex.c \
             $(PRINTF_DIR)/ft_int_putchar.c \
			 $(PRINTF_DIR)/ft_int_putnbr_base.c \
			 $(PRINTF_DIR)/ft_int_putstr.c \

OBJ = $(SRC:.c=.o) $(PRINTF_SRC:.c=.o)

# headers (objects rebuild when these change)
HEADERS = libft.h $(PRINTF_DIR)/ft_printf.h

all: $(NAME)

$(NAME): $(OBJ)
	$(AR) $@ $^

%.o: %.c $(HEADERS)
	$(CC) $(CFLAGS) -c -o $@ $<

clean:
	$(RM) $(OBJ)

fclean: clean
	$(RM) $(NAME)

re: fclean all

.PHONY: all clean fclean re