# Import required libraries
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from the .env file
load_dotenv()

# Retrieve the API key securely
api_key = os.getenv("GEMINI_API_KEY")

# Create a Gemini API client
client = genai.Client(api_key=api_key)

# Display welcome message and instructions
print("Welcome to AI Assistant")
print("Type 'exit' to close the assistant.\n")

# Run the assistant continuously
while True:

    # Take a question from the user
    prompt = input("You: ")

    # Check if the user wants to exit
    if prompt.lower().strip() == "exit":
        print("AI: Goodbye!")
        break

    # Skip empty user input
    if not prompt.strip():
        continue

    # Handle potential API errors
    try:

        # Send the user's prompt to the Gemini model
        response = client.models.generate_content(

            # Specify the AI model
            model="gemini-3.5-flash-lite",

            # Pass the user's question
            contents=prompt,

            # Configure model generation settings
            config=types.GenerateContentConfig(

                # Control response randomness
                temperature=0.5,

                # Set the maximum output token limit
                max_output_tokens=1024
            )
        )

        # Display the generated AI response
        print("\nAI:", response.text, "\n")

    # Catch and display errors without stopping the loop
    except Exception as e:
        print("Error:", e)