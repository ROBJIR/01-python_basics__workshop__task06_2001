import sys
import time
# configurations for application
from datetime import datetime

def sys_exit(message: str ="" ) -> str:
    if message=="":
        message(f"\n... bye, bye")
    else:
        message(f"\n{message}")
    sys.exit(0)

def message(message: str ="", type: str = "message") -> int:
    if message=="":
        message="?"
    match type.lower():
        case "error":
            message="ERROR: "+message
        case "warning":
            message="warning: "+message
        case "date-time":
            message = datetime.now().strftime("%Y-%m-%d %H:%M:%S: ") + message
        case "time":
            message = datetime.now().strftime("%H:%M:%S: ") + message
        case _:
            message = message
    print(f"{message}")
    return 0

# prints standard header
def workshop_task_header(cfg_app_code) -> str:
    header_string=60 * "-" + "\n" + f"{cfg_app_code}" + "\n" + 60 * "-"
    print(header_string)
    return header_string

# prints standard footer
def workshop_task_footer() -> str:
    #footer_string="--- end "+52*"-"
    footer_string=""
    print(footer_string)
    return footer_string

def sleeper(secs: float=1, type: str = "sleep") -> None:
    match type.lower():
        case "sleep":
            time.sleep(secs)
        case _:
            time.sleep(secs)
    return 0