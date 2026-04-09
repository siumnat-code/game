import random
import os
import time

# Ukuran papan
WIDTH = 20
HEIGHT = 10

def print_board(snake, food):
    os.system('cls' if os.name == 'nt' else 'clear')
    for y in range(HEIGHT):
        row = ""
        for x in range(WIDTH):
            if (x, y) in snake:
                row += "O"
            elif (x, y) == food:
                row += "*"
            else:
                row += "."
        print(row)

def move_snake(direction, snake):
    head_x, head_y = snake[0]
    if direction == "w":
        head_y -= 1
    elif direction == "s":
        head_y += 1
    elif direction == "a":
        head_x -= 1
    elif direction == "d":
        head_x += 1
    new_head = (head_x, head_y)
    return new_head

def main():
    snake = [(WIDTH // 2, HEIGHT // 2)]
    direction = "d"
    food = (random.randint(0, WIDTH-1), random.randint(0, HEIGHT-1))
    score = 0

    while True:
        print_board(snake, food)
        print(f"Skor: {score}")
        print("Kontrol: W=atas, S=bawah, A=kiri, D=kanan")

        # Input arah
        inp = input("Arah: ").lower()
        if inp in ["w", "a", "s", "d"]:
            direction = inp

        new_head = move_snake(direction, snake)

        # Cek tabrakan
        if (new_head in snake) or not (0 <= new_head[0] < WIDTH and 0 <= new_head[1] < HEIGHT):
            print("Game Over!")
            break

        snake.insert(0, new_head)

        # Makan makanan
        if new_head == food:
            score += 1
            food = (random.randint(0, WIDTH-1), random.randint(0, HEIGHT-1))
        else:
            snake.pop()

        time.sleep(0.1)

if __name__ == "__main__":
    main()b