import time
from post_replies import run_post_replies
from load_fake_reviews import run_loading
from triage import run_triage
from handle_taps import run_handle_taps
from draft_reply import run_drafting
from send_drafts import run_send_draft
from alert_urgent import run_urgent_alert  
from run_checks import run_quality_checks

PIPELINE_EVERY = 30 * 60
last_run = 0

while True:
    if time.time() - last_run > PIPELINE_EVERY:
        run_loading()
        run_triage()
        run_urgent_alert()
        run_drafting()
        run_quality_checks()
        run_send_draft()
        last_run = time.time()
    
    try:
        run_handle_taps()
        run_post_replies()
    except Exception as error:
        print("Telegram check failed, trying again in 3 seconds:", error)
        
        
    time.sleep(3)
    
    
    