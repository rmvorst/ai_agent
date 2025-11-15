import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types



def main():
    user_prompt = sys.argv[1]
    if user_prompt is not None:
        load_dotenv()

        # Set up Gemini API client
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)

        # Generate content using Gemini model
        messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
        )
        usage_metadata = response.usage_metadata

        # Print responses and prompt/response token counts (if verbose flag is set)
        print(response.text)
        if sys.argv[2] == "--verbose":
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
            print(f"Response tokens: {usage_metadata.candidates_token_count}")
    
    else: # No input provided
        print("Error: No input provided.")
        sys.exit(1)



if __name__ == "__main__":
    main()
