def chatbot():
    print("🤖 Gaurav's Chatbot: Namaste! I'm your AI assistant. Type 'exit' to end the chat.\n")

    while True:
        user_input = input("You: ").lower().strip()
        user_input = ' '.join(user_input.split()) 
        if any(x in user_input for x in ["exit", "quit", "bye"]):
            print("🤖 Gaurav's Chatbot: Farewell! Best of luck with your AI journey 🚀")
            break

        elif any(x in user_input for x in ["hello", "hi", "hey"]):
            print("🤖 Gaurav's Chatbot: Hello there! How can I help you today?")

        elif "how are you" in user_input:
            print("🤖 Gaurav's Chatbot: I'm all circuits and logic—but I feel fantastic!")

        elif "your name" in user_input or "who are you" in user_input:
            print("🤖 Gaurav's Chatbot: I'm Gaurav's Chatbot, your AI buddy 🤖")

        elif "who made you" in user_input:
            print("🤖 Gaurav's Chatbot: I was developed by Gaurav during his CodSoft AI internship!")

        elif "internship" in user_input or "intership" in user_input:
            print("🤖 Gaurav's Chatbot: The internship includes 5 tasks. You need to complete at least 3 to get your certificate.")

        elif "tasks" in user_input or "task list" in user_input:
            print("🤖 Gaurav's Chatbot: The tasks include Chatbot, Tic Tac Toe AI, Image Captioning, Recommendation System, and Face Recognition.")

        elif "github" in user_input:
            print("🤖 Gaurav's Chatbot: Upload your task folders to a GitHub repo named 'CODSOFT' and share the link when submitting.")

        elif "video" in user_input or "recording" in user_input:
            print("🤖 Gaurav's Chatbot: Record a demo video for each task, upload it, and share the link—LinkedIn posting is a plus!")

        elif "linkedin" in user_input:
            print("🤖 Gaurav's Chatbot: Post your work using hashtags like #codsoft #internship #artificialintelligence. Make it shine!")

        elif "help" in user_input or "assist" in user_input:
            print("🤖 Gaurav's Chatbot: You can ask me about tasks, submissions, deadlines, or just tech stuff in general!")

        elif "thank" in user_input:
            print("🤖 Gaurav's Chatbot: You're welcome! Keep up the great work 💪")

        elif "kasa ahes" in user_input or "kasa ahees" in user_input:
            print("🤖 Gaurav's Chatbot: एकदम ठिक आहे! तुम्ही सांगा कसं चाललंय कोडिंग? 😄")

        else:
            print("🤖 Gaurav's Chatbot: Hmm... I didn't get that. Try asking about internship, tasks, or say hi!")

if __name__ == "__main__":
    chatbot()
