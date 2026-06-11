import google.generativeai as genai

genai.configure(api_key="AIzaSyCkALAmom6scuNUVZ03n1z1LVPRLWhrjsw")

for model in genai.list_models():
    if "generateContent" in model.supported_generation_methods:
        print(model.name)