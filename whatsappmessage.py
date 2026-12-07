import pywhatkit
phone="+917507506603"
message="Hello how are you"
pywhatkit.sendwhatmsg_instantly(phone_no=phone
                                ,message=message,
                                wait_time=3,
                                tab_close=True,
                                close_time=3)
print("whatsup message sent")
