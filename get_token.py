def get_token_count(token_type):
    try:
        return token_type
    except:
        raise RuntimeError

def main():
    import os
    from dotenv import load_dotenv
    from google import genai

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API key not found.")

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    )
    prompt_token_count = get_token_count(response.usage_metadata.prompt_token_count)
    candidates_token_count = get_token_count(response.usage_metadata.candidates_token_count)

    print(f'Prompt tokens: {prompt_token_count}')
    print(f'Response tokens: {candidates_token_count}')
    print(response.text)

if __name__ == "__main__":
    main()
