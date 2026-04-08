import pyautogui as pag
import pyscreeze
import time
from config import *

#functions
def farm(rss : str) :
    time.sleep(5)
    #to open world
    #pag.press("enter")
    pag.click(farm_location["space"])
    #farm 5 rss node
    for i in range(5):
        time.sleep(FARM_DELAY)
        pag.press("f")
        time.sleep(FARM_DELAY)
        if(i == 0) :
            pag.click(farm_location[rss])
            time.sleep(FARM_DELAY)
        pag.click(farm_location[f"{rss}_search"])
        time.sleep(FARM_DELAY + 2)
        pag.click(farm_location["gather"])
        time.sleep(FARM_DELAY)
        pag.click(farm_location["create_legion"])
        time.sleep(FARM_DELAY)
        pag.click(farm_location["delete_deputy"])
        time.sleep(0.5)
        pag.click(farm_location["legion_size"])
        time.sleep(0.5)
        pag.typewrite(LEGION_SIZE, interval=0.05)
        time.sleep(0.1)
        pag.click(farm_location["confirm_size"])
        time.sleep(1)
        pag.click(farm_location["march"])


def change_account() :
    time.sleep(5)
    pag.click(setting_location["profile"])
    time.sleep(ACT_DELAY)
    pag.click(setting_location["settings"])
    time.sleep(0.1)
    pag.click(setting_location["settings"])
    time.sleep(ACT_DELAY)
    pag.click(setting_location["acc/char"])
    time.sleep(ACT_DELAY)
    pag.click(setting_location["accounts"])
    time.sleep(ACT_DELAY + 4)
    pag.click(setting_location["switch_account"])
    time.sleep(ACT_DELAY + 4)
    pag.click(setting_location["start_acc"])
    time.sleep(SWITCH_ACCOUNT_DELAY)    
    pag.click(setting_location["fullscreen"])



def change_character(c : int) :
    time.sleep(5)
    pag.click(setting_location["profile"])
    time.sleep(ACT_DELAY)
    pag.click(setting_location["settings"])
    time.sleep(0.1)
    pag.click(setting_location["settings"])
    time.sleep(ACT_DELAY)
    pag.click(setting_location["acc/char"])
    time.sleep(ACT_DELAY)
    pag.click(setting_location[f"char{c}"])
    time.sleep(ACT_DELAY)
    pag.click(setting_location["confirm_switch_char"])
    time.sleep(SWITCH_CHAR_DELAY)    
    pag.click(setting_location["fullscreen"])