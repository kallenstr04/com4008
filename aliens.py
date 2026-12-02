import pygame

#Each alien is drawn from a small grid X = a coloured square . = empty.
#All three are 11 wide and 8 tall so the columns line up.
SQUID_PATTERN = [
    "....XXX....",
    "..XXXXXXX..",
    ".XX.XXX.XX."
    ".XXXXXXXXX.",
    "...X...X...",
    "..X.XXX.X..",
    ".X.......X.",
    "X.........X",
]

CRAB_PATTERN = [
    "...X...X...",
    "....XXX....",
    "..XXXXXXX..",
    ".X.XXXXX.X.",
    ".XXXXXXXXX.",
    "..XXX.XXX..",
    ".X.......X.",
    "..X.....X..",
]

OCTUPUS_PATTERN = [
     "...XXXXX...",
    ".XXXXXXXXX.",
    "XXX..X..XXX",
    "XXXXXXXXXXX",
    ".XXX...XXX.",
    "..X.XXX.X..",
    ".X.......X.",
    "X.X.....X.X",
]

