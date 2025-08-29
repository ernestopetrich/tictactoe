import pygame as pg


pg.init()

screen = pg.display.set_mode((600, 600))
clock = pg.time.Clock()
font = pg.font.SysFont("Comic Sans", 50)
font2 = pg.font.SysFont("Comic Sans", 20)

white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
yellow = (255, 255, 0)

pg.display.set_caption("Tic Tac Toe")

posiciones = [  [0, 0, 0],
                [0, 0, 0],
                [0, 0, 0],] 

def draw_board():
    screen.fill(black)
    pg.draw.line(screen, white, (200, 0), (200, 600), 5)
    pg.draw.line(screen, white, (400, 0), (400, 600), 5)
    pg.draw.line(screen, white, (0, 200), (600, 200), 5)
    pg.draw.line(screen, white, (0, 400), (600, 400), 5)
    pg.display.flip()
    pg.display.update()

def draw_x(x, y, color):
    pg.draw.line(screen, color, (x * 200 + 50, y * 200 + 50), (x * 200 + 150, y * 200 + 150), 5)
    pg.draw.line(screen, color, (x * 200 + 150, y * 200 + 50), (x * 200 + 50, y * 200 + 150), 5)
    pg.display.flip()
    pg.display.update()

def draw_o(x, y, color):
    pg.draw.circle(screen, color, (x * 200 + 100, y * 200 + 100), 50, 5)
    pg.display.flip()
    pg.display.update()

def check_winner():
    for row in range(3):
        if posiciones[row][0] == posiciones[row][1] == posiciones[row][2] != 0:
            return posiciones[row][0]
    for col in range(3):
        if posiciones[0][col] == posiciones[1][col] == posiciones[2][col] != 0:
            return posiciones[0][col]
    if posiciones[0][0] == posiciones[1][1] == posiciones[2][2] != 0:
        return posiciones[0][0]
    if posiciones[0][2] == posiciones[1][1] == posiciones[2][0] != 0:
        return posiciones[0][2]
    return 0

def change_color_winner(winner, vector):
    
    if winner == 1:
        x_x1 = vector[0][0]//200
        y_x1 = vector[0][1]//200
        x_x2 = vector[2][0]//200
        y_x2 = vector[2][1]//200
        x_x3 = vector[4][0]//200
        y_x3 = vector[4][1]//200
        draw_x(x_x1, y_x1, green)
        draw_x(x_x2, y_x2, green)
        draw_x(x_x3, y_x3, green)
    if winner == 2:
        x_o1 = vector[1][0]//200
        y_o1 = vector[1][1]//200
        x_o2 = vector[3][0]//200
        y_o2 = vector[3][1]//200
        x_o3 = vector[5][0]//200
        y_o3 = vector[5][1]//200
        draw_o(x_o1, y_o1, green)
        draw_o(x_o2, y_o2, green)
        draw_o(x_o3, y_o3, green)

def blank(x, y):
    match x, y:
        case 0,0:
            pg.draw.rect(screen, black, (10, 10, 180, 180))
        
        case 0,1:
            pg.draw.rect(screen, black, (210, 10, 180, 180))
        
        case 0,2:
            pg.draw.rect(screen, black, (410, 10, 180, 180))
            
        case 1,0:
            pg.draw.rect(screen, black, (10, 210, 180, 180))
        
        case 1,1:
            pg.draw.rect(screen, black, (210, 210, 180, 180))
            
        case 1,2:
            pg.draw.rect(screen, black, (410, 210, 180, 180))
        
        case 2,0:
            pg.draw.rect(screen, black, (10, 410, 180, 180))

        case 2,1:
            pg.draw.rect(screen, black, (210, 410, 180, 180))
        
        case 2,2:
            pg.draw.rect(screen, black, (410, 410, 180, 180))
    pg.display.flip()
    pg.display.update()


def main():
    draw_board()
    turn = 1
    running = True
    winner = 0
    pos_mouse = []
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            if event.type == pg.MOUSEBUTTONDOWN:
                if winner != 0:
                    running = False
                else:
                    x, y = event.pos
                    pos_mouse.append((x, y))
                    col = x // 200
                    row = y // 200

                    if posiciones[row][col] == 0:
                        posiciones[row][col] = turn

                        if turn == 1:
                            draw_x(col, row, red)
                            turn = 2
                        else:
                            draw_o(col, row, blue)
                            turn = 1
                        winner = check_winner()
                    
                    elif posiciones[row][col] != 0:
                        posiciones[row][col] = turn

                        print(row, col)
                        blank(row, col)

                        if turn == 1:
                            
                            draw_x(col, row, red)
                            turn = 2
                        else:
                            draw_o(col, row, blue)
                            turn = 1
                        winner = check_winner()

                    if winner != 0:
                        print(f"Player {winner} wins!")
                        text_surface = font.render(f"Player {winner} wins!", True, yellow)
                        text_surface2 = font2.render("Click to quit", True, yellow)
                        text_rect = text_surface.get_rect(center=(600//2, 600//2))
                        text_rect2 = text_surface2.get_rect(center=(600//2, 700//2))
                        screen.blit(text_surface, text_rect)
                        screen.blit(text_surface2, text_rect2)
                        change_color_winner(winner, pos_mouse)
                        ##pg.display.flip()
                        
        clock.tick(30)
    pg.quit()

if __name__ == "__main__":
    main()