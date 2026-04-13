import os

from dotenv import load_dotenv
from prompts import system_prompt
from functions.call_function import call_function


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("API key not found")

# Parse command-line arguments
import argparse
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

from google import genai

client = genai.Client(api_key=api_key)

model = "gemma-4-31b-it"
contents = args.user_prompt

messages = [genai.types.Content(role="user", parts=[genai.types.Part(text=args.user_prompt)])]

from functions.call_function import available_functions

def main():
    for _ in range(20):
        response = client.models.generate_content(
            model=model,
            contents=messages,
            config=genai.types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            )
        )

        if (response.usage_metadata != None):
            prompt_token_count = response.usage_metadata.prompt_token_count
            response_token_count = response.usage_metadata.candidates_token_count
        else:
            raise RuntimeError("Usage metadata not found (this likely indicates an issue with the API response)")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {response_token_count}")

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.function_calls:
            function_results = []
            for function_call in response.function_calls:
                if _ == 20:
                    print("Reached maximum number of function calls")
                    exit(1)
                print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = call_function(function_call)
                if not function_call_result.parts:
                    raise Exception(f"Error: function call {function_call.name} failed")
                else:
                    if not function_call_result.parts[0].function_response.response:
                        raise Exception(f"Error: function call {function_call.name} failed")
                    else:
                        function_results.append(function_call_result.parts[0])
                        if args.verbose:
                            print(f"-> {function_call_result.parts[0].function_response.response}")
        else:
            print(response.text)
            break

        messages.append(genai.types.Content(role="user", parts=function_results))

if __name__ == "__main__":
    main()
