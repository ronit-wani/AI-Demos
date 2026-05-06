from google import genai
from google.genai import types
import os

# Set your API key here
os.environ["GOOGLE_API_KEY"] = "AIzaSyBp_F7noOAOGwWo-Tq_Y9bYlhNP_jgfhcs"

# Configure the Gemini model
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
#model = genai.GenerativeModel('gemini-1.5-pro')

# PROMPT = """
# Generate an ideal Dockerfile for {language} with best practices. Just share the dockerfile without any explanation between two lines to make copying dockerfile easy.
# Include:
# - Base image
# - Installing dependencies
# - Setting working directory
# - Adding source code
# - Running the application
# """

def generate_dockerfile(language):
   # response = model.generate_content(PROMPT.format(language=language))
    response = client.models.generate_content(
        model='gemini-flash-latest',
        contents= '''Generate an ideal Dockerfile for "{language}" with best practices. Just share the dockerfile without any explanation between two lines to make copying dockerfile easy.
                Include:
                - Base image
                - Installing dependencies
                - Setting working directory
                - Adding source code
                - Running the application
                '''.format(language=language),
        config=types.GenerateContentConfig(
        tools=[{'code_execution': {}}]
            ) 
    )
    return response.text

if __name__ == '__main__':
    language = input("Enter the programming language: ")
    dockerfile = generate_dockerfile(language)
    print("\nGenerated Dockerfile:\n")
    print(dockerfile)


