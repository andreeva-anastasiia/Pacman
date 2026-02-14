We implemented Pac-Man based on classic version Pac-Man Complete. Game consists of main character Pac-Man, who is aiming to eat all the dots on the level maze and ghosts that are chasing Pac-Man. There are three levels, each level have different ghosts. On each level there are powerdots that enable to freeze ghosts. In frozen state ghosts can not eat Pac-Man, but Pac-Man can eat them and get extra points for it. After ghost was eaten, it return to ghosts home in the middle of the map, where Pac-Man is not allowed to enter. In each levels there are fruits that give Pac-Man different features: coin - gold one adds extra points, teleport - move Pac-Man to other part of the map depending on ghosts locations, bomb - kills the nearest ghost.
In first level there are four basic Pac-Man ghosts: Blinky, Pinky,Inky and Clyde. In second level we have Sue instead of Pinky and in third level also Funky in stead of Clyde.
Each ghost have two basic motion modes: chase(20 sec.) and scatter(7 sec) that change one after another. In scatter mode they are following one of the map corners.
Blinky in chase mode follow Pac-Man directly.
Inky in chase mode follow two cells in front of Pacman, but on the same time he is trying to move together with Blinky.
Pinky is trying to follow 4 cells ahead of the Pacman
Clyde’s chasing mode depends on the distance to Pacman. He is chasing Pacman directly until he is 8 cells away from him, then the mode changes to scatter.
Sue has similar to Clyde behavior.
Funky is trying to move along with Sue, but when he is the 8 cells radius of the Pacman position he changes his goal to Pacman.

The begging of the game in menu to select play mode: normal mode or special mode for AI, that automatically restart game after Pac-Man death or when he has won.
Normal mode gives opportunities for player to choose how to play: one level after another or choose a particular one he wants to play. 
Sounds are implemented for whole game, Pac-Man's or ghosts'S death and when dots or fruits are eaten. In AI mode they are off for default, but could be switched on with button.
In normal mode they could be switched off with the same button.

The whole code is partitioned in different classes. For characters and their behavior the class objects is responsible. It describes all modes of ghosts and also defines Pac-Man movements. 

The movements of all characters are limited by paths from nodes class. The whole maze represented as connection of nodes and paths between them, that are encoded as numbers in levels - txt files.1, 2 and «n» for nodes, 0 and «-» for paths. 1 as normal node, 2 - node with powerdot and «n» is node without dot for nodes around ghosts home. 0 is for normal path where all characters can move, «n» is path without dots. This way all characters move between these nodes along the paths.
In order to render the map we also used numbers to encode types of elements to draw: 3 and 4 for vertical/horizontal lines and 5,6,7 and 8 for the corner arc : top rigth/left and bottom left /right respectively. To draw the door in ghosts home we used another number - 9 as it is the only graphic element in the map that is white aside from dots.

Fruits are described in awards class. They appear on the map depending on the number of eaten by Pac-Man dots one after another. When Pac-Man collide with fruits the function actuates depending on fruit type explained above.

Additional class Vectors was used for all computational of vectors: distance between characters, position and radius between them.

Class button was added for buttons used in menu and for sound button in the game.





.