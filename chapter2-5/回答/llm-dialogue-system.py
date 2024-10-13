import openai
import json
from datetime import datetime

class LLMDialogueSystem:
    def __init__(self, api_key):
        openai.api_key = api_key
        self.conversation_history = []
        self.user_preferences = {}

    def process_input(self, user_input):
        # 会話履歴に追加
        self.conversation_history.append({"role": "user", "content": user_input})
        
        # システムメッセージの作成
        system_message = self.create_system_message()
        
        # LLMに対する問い合わせ
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_message},
                *self.conversation_history
            ]
        )
        
        # 応答の解析
        ai_response = json.loads(response.choices[0].message['content'])
        
        # 会話履歴に追加
        self.conversation_history.append({"role": "assistant", "content": ai_response["response"]})
        
        # ユーザー嗜好の更新
        if "user_preferences" in ai_response:
            self.update_user_preferences(ai_response["user_preferences"])
        
        return ai_response["response"]

    def create_system_message(self):
        return f"""
        You are an AI assistant for a restaurant, capable of handling reservations, menu inquiries, and customer complaints. 
        Manage the conversation flow naturally, transitioning smoothly between different functions as needed.
        Current date and time: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        User preferences: {json.dumps(self.user_preferences)}
        Respond in JSON format with the following structure:
        {{
            "response": "Your response to the user",
            "current_function": "reservation|menu|complaint|general",
            "user_preferences": {{
                "key": "value"
            }}
        }}
        """

    def update_user_preferences(self, new_preferences):
        self.user_preferences.update(new_preferences)

# 使用例
dialogue_system = LLMDialogueSystem("your-api-key-here")

# 予約の例
print(dialogue_system.process_input("こんにちは、予約したいのですが"))
print(dialogue_system.process_input("明日の夜7時、4名でお願いします"))

# メニュー照会の例
print(dialogue_system.process_input("おすすめの料理はありますか？"))

# 苦情対応の例
print(dialogue_system.process_input("先日の料理が少し塩辛かったです"))

# 機能間の遷移の例
print(dialogue_system.process_input("やっぱり予約をキャンセルして、別の日に変更したいです"))
