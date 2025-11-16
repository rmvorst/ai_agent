import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import *
from functions.get_file_content import *
from functions.run_python_file import *
from functions.write_file import *
from config import SYSTEM_PROMPT

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    callable_function = {"get_files_info": get_files_info,
                         "get_file_content": get_file_content,
                         "run_python_file": run_python_file,
                         "write_file": write_file,
                         }
    if function_call_part.name in callable_function:
        function_to_call = callable_function[function_call_part.name]
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"result": function_to_call("calculator", **function_call_part.args)},
                ),
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"}
                ),
            ],
        )


def main():
    user_prompt = sys.argv[1]
    if user_prompt is not None:
        load_dotenv()

        # Set up Gemini API client
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)

        available_functions = types.Tool(
            function_declarations=[
                schema_get_files_info(),
                schema_get_files_content(),
                schema_run_python_file(),
                schema_write_file(),
            ]
        )


        # Generate content using Gemini model
        messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=SYSTEM_PROMPT),
        )
        usage_metadata = response.usage_metadata

        # Print responses and prompt/response token counts (if verbose flag is set)
        
        if response.function_calls:
            function_call_return = call_function(response.function_calls[0])
            if function_call_return.parts[0].function_response.response:
                if "--verbose" in sys.argv:
                    print(f"-> {function_call_return.parts[0].function_response.response}")
            else:
                raise Exception("Function call failed.")
        else:
            print(response.text)
            if "--verbose" in sys.argv:
                print(f"User prompt: {user_prompt}")
                print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
                print(f"Response tokens: {usage_metadata.candidates_token_count}")
    
    else: # No input provided
        print("Error: No input provided.")
        sys.exit(1)




if __name__ == "__main__":
    main()
