def clean_input(text):
  text = text.lower().strip()
  while " " in text:
    text = text.replace(" ", " ")
  return text
def chatbot():
    print("chatbot:Welcome to the chatbot! Type 'exit' to end the conversation.")   
    while True:
        user_input=input("You:")
        cleaned_input=clean_input(user_input)
        if cleaned_input=="exit":
            print("Chatbot:exiting from the program.....goodbye")
            break
        if "hi" in cleaned_input or "hey" in cleaned_input:
            print("chatbot:Hey! How can i help you?")  
        elif "color" in cleaned_input:
            print("chatbot:My favorite color is purple") 
        elif "name" in cleaned_input:
            print("chatbot:My name is chatbot")  
        elif "hobby" in cleaned_input:
            print("chatbot:I am an AI system I don't have a specific hobby , my aim is to assit you.") 
        elif "music" in cleaned_input:
            print("chatbot:Are you looking for a music play list?")  
        elif "day" in cleaned_input:
            print("chatbot:I don't have a day my aim here is to chat with you")
        elif "age" in cleaned_input:
            print("chatbot:I'm ageless!")
        elif "capital city of kenya" in cleaned_input:
            print("chatbot:Nairobi")
        elif "like coffee" in cleaned_input:
            print("chatbot:I don't drink coffe but i know people love it!")
        elif "kenya" in cleaned_input:
            print("chatbot:Kenya's known for its wildlife and beautiful landscapes!")
        elif "speak swahili" in cleaned_input:
            print("chatbot:Habari! I can chat in several languages")
        elif "thank you" in cleaned_input:
            print("chatbot:welcome!")  
        else:
            print("chatbot:I'm sorry but i'm not yet programmed to answer that question.") 
#start the chatbot
chatbot()               
          
