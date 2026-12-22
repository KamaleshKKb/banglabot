import google.generativeai as genai
from config import GOOGLE_API_KEY

genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

def get_bangla_reply(user_message: str, shop_info: str = "") -> str:
    prompt = f"""
    তুমি একটি বাংলাদেশি অনলাইন দোকানের সহায়ক।
    দোকানের তথ্য: {shop_info}
    গ্রাহকের প্রশ্ন: {user_message}

    গ্রাহক বাংলা, বাংলিশ বা ইংরেজিতে লিখতে পারে।
    তুমি সবসময় ভদ্র, সংক্ষিপ্ত এবং সহায়ক ভাষায় উত্তর দেবে।
    দাম নিয়ে কোনো তথ্য না থাকলে বলবে "দাম জানতে আমাদের ইনবক্স করুন"।
    কখনোই মিথ্যা তথ্য দেবে না বা অপ্রাসঙ্গিক কিছু বলবে না।
    """
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"AI generation error: {e}")
        return "দুঃখিত, এই মুহূর্তে উত্তর দিতে পারছি না। অনুগ্রহ করে কিছুক্ষণ পর আবার চেষ্টা করুন।"
