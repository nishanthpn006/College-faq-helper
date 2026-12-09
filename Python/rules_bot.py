print("Hello! I am the college helper. Type bye to stop.")

while True:
    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Goodbye!")
        break

    elif "library" in question:
        print("Bot: The library is open 8:30 am to 6:00 pm, Monday to Saturday.")

    elif "admin" in question:
        print("Bot: The Admin Block is in front of the entrance.")

    elif "bus" in question:
        print("Bot: Apply for a bus pass at the transport office.")

    elif "exam" in question or "hall ticket" in question:
        print("Bot: Download your hall ticket from the student portal one week before exams.")

    elif "attendance" in question:
        print("Bot: Students need at least 75 percent attendance to write the semester exam.")

    elif "hostel" in question:
        print("Bot: Hostel gates close at 8:30 pm.")

    elif "fee" in question or "fees" in question:
        print("Bot: Pay your semester fees through the student portal or accounts office.")

    elif "canteen" in question:
        print("Bot: The canteen is beside the main academic block.")

    else:
        print("Bot: I do not know. Please contact the office.")