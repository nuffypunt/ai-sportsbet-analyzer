import time
from .analyze import check_for_value

SLEEP = 300  # 5 minutes

def run_forever():
    print("[run_loop] Starting loop. Ctrl+C to stop.")
    while True:
        try:
            check_for_value()
        except Exception as e:
            print(f"[run_loop] Error in check_for_value: {e}")
        time.sleep(SLEEP)

if __name__ == '__main__':
    run_forever()
