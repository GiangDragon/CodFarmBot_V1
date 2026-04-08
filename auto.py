import pyautogui as pag
import pyscreeze
import time
from config import *
from modules import *
#main
time.sleep(5)
c = 1
while (c <= 5) :
    if(Acc[1][c - 1] != "null") :
        farm(Acc[1][c - 1])
    if(c < 5) :
        change_character(c + 1)
    else :
        change_character(1)
    c+=1
change_account()
c = 1
while (c <= 5) :
    if(Acc[2][c - 1] != "null") : 
        farm(Acc[2][c - 1])
    if(c < 5) :
        change_character(c + 1)
    else :
        change_character(1)
    c+=1
change_account()
