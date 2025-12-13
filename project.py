import os
from dotenv import load_dotenv

load_dotenv()


import pytesseract as tees
from PIL import Image
import google.generativeai as genai

img = Image.open('Untitled.png')
extracted_text = tees.image_to_string(img)


model = genai.GenerativeModel('gemini-2.0-flash-exp')

prompt = (
    'Please review the following text for grammar mistakes, extra spacing, and other issues. '
    'Then, provide the corrected text along with any notes about the changes you made.\n\n'
    f'{extracted_text}'
)

response = model.generate_content(prompt)

print("Gemini's review and corrections")
print(response.text)