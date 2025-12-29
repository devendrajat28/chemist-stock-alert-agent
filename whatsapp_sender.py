import pywhatkit
import time

def send_whatsapp_alert(message, phone="+916261262418"):
    """
    phone format: +916261262418
    WhatsApp Web must be logged in
    """
    # wait 10 sec for browser
    pywhatkit.sendwhatmsg_instantly(
        phone_no=phone,
        message=message,
        wait_time=10,
        tab_close=True
    )
    time.sleep(5)
