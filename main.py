##! Notes: Render Maze (without controll)
##! My Structure:
##!                 1) ##! - Important info
##!                 2) ##> - Global (Named) block of code (*Has a name*)
##!               2.1) #>N - (N - number)
##!                 3) ##$ - Functions's block of code (*Has a name*)
##!                 4) #$$ - Functions's (global) block of code (*Has a name*)
##!                 5) ##& - Variables's block of code
##!                 6) #&& - Variables's (global) block of code
##!                 7) ##  - Commemnt
##!                 8) ##* - Other types (*some times have a description/name*)
###
import curses
from time import sleep


#$$ pre-Render func #########
def make_box_border(width, left, center, right):
    width -= 2
    string = left
    for i in range(width):
        string += center
    string += right
    return string


def next_step_down(x, y):
    y += 1
    return x, y


def next_step_right(x, y):
    x += 1
    return x, y


def find_player(maze, symbol="P"):
    for i in range(len(maze)):
        for ii in range(len(maze[i])):
            if maze[i][ii] == symbol:
                return [i, ii]


def init_block_effect(block):
    if block == " ": return 0
    if block == "#" or block == "w" or block == "W": return 1
    if block == "=": return 88
    else: return 99


def player_move(maze, player, key):
    if key == 259:
        if player[0] < 1: return maze, player, True
        next_block = maze[player[0] - 1][player[1]]
        next_block_code = init_block_effect(next_block)
        # Wall block
        if next_block_code == 1: return maze, player, True
        if next_block_code == 88:
            maze[player[0] - 1][player[1]], maze[player[0]][player[1]] = maze[
                player[0]][player[1]], " "
            return maze, player, False
        maze[player[0] - 1][player[1]], maze[player[0]][player[1]] = maze[
            player[0]][player[1]], maze[player[0] - 1][player[1]]
        player[0] -= 1
        return maze, player, True
    if key == 258:
        if player[0] == (len(maze) - 1): return maze, player, True
        next_block = maze[player[0] + 1][player[1]]
        next_block_code = init_block_effect(next_block)
        # Wall block
        if next_block_code == 1: return maze, player, True
        if next_block_code == 88:
            maze[player[0] + 1][player[1]], maze[player[0]][player[1]] = maze[
                player[0]][player[1]], " "
            return maze, player, False
        maze[player[0] + 1][player[1]], maze[player[0]][player[1]] = maze[
            player[0]][player[1]], maze[player[0] + 1][player[1]]
        player[0] += 1
        return maze, player, True
    if key == 260:
        if player[1] < 0: return maze, player, True
        next_block = maze[player[0]][player[1] - 1]
        next_block_code = init_block_effect(next_block)
        # Wall block
        if next_block_code == 1: return maze, player, True
        if next_block_code == 88:
            maze[player[0]][player[1] - 1], maze[player[0]][player[1]] = maze[
                player[0]][player[1]], " "
            return maze, player, False
        maze[player[0]][player[1] - 1], maze[player[0]][player[1]] = maze[
            player[0]][player[1]], maze[player[0]][player[1] - 1]
        player[1] -= 1
    if key == 261:
        if player[1] == (len(maze[0]) - 1): return maze, player, True
        next_block = maze[player[0]][player[1] + 1]
        next_block_code = init_block_effect(next_block)
        # Wall block
        if next_block_code == 1: return maze, player, True
        if next_block_code == 88:
            maze[player[0]][player[1] + 1], maze[player[0]][player[1]] = maze[
                player[0]][player[1]], " "
            return maze, player, False
        maze[player[0]][player[1] + 1], maze[player[0]][player[1]] = maze[
            player[0]][player[1]], maze[player[0]][player[1] + 1]
        player[1] += 1
    return maze, player, True
    # if player[0] < 1:
    # return maze, player
    # maze[player[0]-1][player[1]], maze[player[0]][player[1]] = maze[player[0]][player[1]], maze[player[0]-1][player[1]]
    # player[0] -= 1
    # return maze, player
    print()
    pass


#$$ Render func #############
def Inir_Text_Colour_Schemes():
    ## Colors schemes ######
    curses.start_color()
    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_BLACK, curses.COLOR_WHITE)
    curses.init_pair(3, curses.COLOR_CYAN, curses.COLOR_BLACK)


def RenderString(stdscr,
                 string,
                 x,
                 y,
                 color_pair=1):  ## color_pair = BLACK on WHITE (default)
    stdscr.addstr(y, x, "{}".format(string), curses.color_pair(color_pair))


def Render_maze(stdscr, maze, x, y):
    maze_w, maze_h = len(maze[0]), len(maze)
    #>1 pre-Render: Box Top #
    print_string = make_box_border(maze_w + 2, '╒', '═', '╕')
    #>1 Render: print_string (Box Top) 3
    RenderString(stdscr, print_string, x, y)
    x, y = next_step_down(x, y)
    #>2 Render: Maze Layers #
    #>2 pre-Render: Maze Layer #
    for row_index in range(maze_h):
        print_string = "│"
        for row_cell in maze[row_index]:
            print_string += str(row_cell)
        print_string += "│"
        #>2 Render: print_string (*maze layer*)
        RenderString(stdscr, print_string, x, y)
        x, y = next_step_down(x, y)
    #>3 pre-Render: Box Bott #
    print_string = make_box_border(maze_w + 2, '└', '─', '┘')
    #>3 Render: print_string (Box Bott)
    RenderString(stdscr, print_string, x, y)
    return True


##> Render: Program #########
def draw(stdscr):
    ##& Maze vars ###########
    # maze =  [
    #             ["#"," ","w","W"],
    #             ["#"," "," ","W"],
    #             [" "," "," ","w"],
    #             ["#","P"," "," "],
    #             ["#"," ","#","#"]
    #         ]

    maze = [[
        "#", "#", "#", " ", " ", " ", "#", "#", "#", "#", "#", " ", " ", " ",
        " ", "#", "#", "#", "#", "#"
    ],
            [
                "#", "P", " ", " ", "#", " ", "#", " ", " ", " ", "#", " ",
                "#", "#", " ", " ", "#", " ", " ", "="
            ],
            [
                "#", " ", "#", "#", " ", "#", "#", "#", "#", " ", "#", " ",
                "#", " ", " ", " ", " ", " ", " ", "#"
            ],
            [
                "#", " ", "#", " ", " ", "#", " ", " ", " ", " ", "#", " ",
                "#", "#", "#", " ", " ", "#", " ", "#"
            ],
            [
                "#", " ", "#", " ", "#", " ", " ", "#", " ", "#", "#", " ",
                "#", " ", " ", "#", " ", "#", " ", "#"
            ],
            [
                "#", " ", "#", " ", "#", "#", " ", "#", " ", " ", " ", " ",
                " ", " ", "#", " ", " ", " ", "#", "#"
            ],
            [
                "#", " ", " ", " ", " ", " ", " ", "#", "#", "#", "#", "#",
                " ", " ", " ", "#", "#", " ", " ", "#"
            ],
            [
                "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#",
                "#", "#", " ", " ", " ", "#", "#", "#"
            ]]
    player = find_player(maze)  # [y, x]
    # player= [3, 1]
    maze_w, maze_h = len(maze[0]), len(maze)
    ##& Vars ################
    scr_h, scr_w = stdscr.getmaxyx()
    y0 = int(round((scr_h - maze_h) / 2, 0))
    x0 = int(round((scr_w - maze_w) / 2, 0))
    xC, yC = x0, y0
    key = 0
    ##* Refresh canvas ######
    stdscr.clear()
    stdscr.refresh()
    ##* Atributes ON ########
    curses.noecho()
    curses.cbreak()
    curses.curs_set(0)
    Inir_Text_Colour_Schemes()
    ##> Render Maze Loop ####
    continue_statment = True
    while (key != ord('q') and continue_statment == True):

        stdscr.clear()

        stdscr.addstr(11, 0, "{}".format(key))

        maze, player, continue_statment = player_move(maze, player, key)
        Render_maze(stdscr, maze, xC, yC)

        stdscr.refresh()

        if key != ord('q') and continue_statment == True:
            key = stdscr.getch()
            # player = player_new

    pass


##* Main ####################
def main():
    curses.wrapper(draw)


##* Main Check ##############
if __name__ == "__main__":
    main()
