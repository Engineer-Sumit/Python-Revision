# Mini Project: Emoji Converter 😊
    #Convert text-based emotions into emojis.

msg = input("Enter Your message : ")

msg = msg.replace(":)","😊")
msg = msg.replace(":(","☹️")
msg = msg.replace(":D","😃")
msg = msg.replace(";)","😉")

print(msg)