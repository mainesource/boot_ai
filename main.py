import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse     # allows arguments to be entered from command line
from call_function import available_functions as af
from call_function import call_function
from prompts import system_prompt


def get_token_count(token_type):
    if token_type == None:
        raise RuntimeError
    else:
        return token_type

def main():    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API key not found.")    
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chat Bot")    
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    
    prompt = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        

        response = client.models.generate_content(
            model='gemini-2.5-flash', contents=prompt, config=types.GenerateContentConfig(tools=[af],system_instruction=system_prompt,temperature=0),
        )
        prompt_token_count = get_token_count(response.usage_metadata.prompt_token_count)
        candidates_token_count = get_token_count(response.usage_metadata.candidates_token_count)

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f'Prompt tokens: {prompt_token_count}')
            print(f'Response tokens: {candidates_token_count}')

        if response.candidates:
            for response_candidate in response.candidates:
                prompt.append(response_candidate)      

        if response.function_calls:
            called_functions = list()
            for function_call in response.function_calls:                
                    function_call_results = call_function(function_call)
                    
                    print(f"Calling function: {function_call.name}({function_call.args})")
                    if not function_call_results.parts:
                        raise Exception(f'no parts')
                    
                    if function_call_results.parts[0].function_response.response == None:
                        raise Exception(f'No response')
                    
                    called_functions.append(function_call_results.parts[0])
                    prompt.append(called_functions)                    
                    print(f"-> {function_call_results.parts[0].function_response.response}")
            continue
        else:
            print(response.text)
        break        
    
if __name__ == "__main__":
    main()
