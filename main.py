# 01-python_basics__workshop__task06_2001
#
from cfg.application import *
from lib.workshop import *
from lib.dice import dice as dice_roll

#
# constants
ROLL_DEFINE='2D6'
#
def table_of_score (computer_message: str = "", human_message: str = "", row_start: str = "", row_end: str ="") -> str:
    SEPARATOR=" | "
    messagee=SEPARATOR+row_start.center(10)+SEPARATOR+computer_message.center(20)+SEPARATOR+human_message.center(20)+SEPARATOR+row_end.center(10)+SEPARATOR
    print(messagee)
    return message

#
def update_score (score: int , roll: int, i: int) -> int:
    if roll == 7 and i>1:
        score = score//roll
    elif roll == 11 and i>1:
        score = score*roll
    else:
        score += roll
    return score

workshop_task_header(CFG_APP_CODE)
# main - start

message("dice: "+ROLL_DEFINE+"","time")

table_of_score(20*"-",20*"-",10*"-",10*"-")
table_of_score("computer","human","2001")
table_of_score(20*"-",20*"-","START",10*"-")

i=0
human_points=0
computer_points=0

while True:
    i += 1
    human_message=""
    computer_message=""

    human_roll = dice_roll(ROLL_DEFINE)
    computer_roll = dice_roll(ROLL_DEFINE)

    human_points = update_score (human_points,human_roll,i)
    computer_points = update_score(computer_points, computer_roll,i)

    human_message = str(human_roll).zfill(3) + " | " + str(human_points).zfill(6)
    computer_message = str(computer_roll).zfill(3) + " | " + str(computer_points).zfill(6)

    table_of_score(computer_message,human_message,"#"+str(i).zfill(3))

    if computer_points >= 2001:
        human_message = ""
        computer_message="!! Computer Wins !!"
        table_of_score(computer_message, human_message, "WINS")
        break
    if human_points >= 2001:
        human_message="!! Human Wins !!"
        computer_message = ""
        table_of_score(computer_message, human_message, "WINS")
        break

    sleeper(0.3)

    if i>350:
        break

table_of_score(20*"-",20*"-","END")
if i > 350:
    message("pocet iteraci presahl " + str(i), "time")
# main - end
workshop_task_footer()
