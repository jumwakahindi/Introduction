#clean the user input
def clean_input(text):
  text = text.lower().strip()
  while " " in text:
    text = text.replace(" ", " ")
  return text
def chatbot():
    #welcome statement
    print("chatbot:Welcome to the chatbot! Type 'exit' to end the conversation.")   
    while True:
        user_input=input("You:")
        #clean the user input
        cleaned_input=clean_input(user_input)
        #type exit
        if cleaned_input=="exit":
            print("Chatbot:exiting from the program.....goodbye")
            break
        #respond to the user input
        #Greetings
        if "hi" in cleaned_input or "hey" in cleaned_input:
            print("chatbot:Hey! How ca i help you?")  
        #ask about bot
        elif "favorite color" in cleaned_input:
            print("chatbot:My favorite color is purple") 
        #name
        elif "name" in cleaned_input:
            print("chatbot:My name is chatbot")  
        #hobby
        elif "hobby" in cleaned_input:
            print("chatbot:I am an AI system I don't have a specific hobby , my aim is to assit you.") 
        elif "music" in cleaned_input:
            print("chatbot:Are you looking for a music play list?")  
        elif "day" in cleaned_input:
            print("chatbot:I don't have a day my aim here is to chat with you")
        else:
            print("chatbot:I'm sorry but i'm not yet programmed to answer that question.") 
#start the chatbot
chatbot()               
          
