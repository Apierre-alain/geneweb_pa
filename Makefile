SRC = ./src/main.py

NAME = legacy

all: $(NAME)

$(NAME): $(SRC)
	cp $(SRC) $(NAME)
	echo "#!/usr/bin/env python3" | cat - $(NAME) > temp && mv temp $(NAME)
	chmod a+x $(NAME)

clean:
	rm -f temp

fclean: clean
	rm -f $(NAME)

re: fclean all

.PHONY: all clean fclean re
