# config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    MAX_CONTEXT_LENGTH = int(os.getenv("MAX_CONTEXT_LENGTH", "5"))
    DEBUG_MODE = os.getenv("DEBUG_MODE", "False").lower() == "true"
    ENCRYPTION_KEY = os.getenv("ENCRYPTION_KEY")

# logger.py
import logging
from logging.handlers import RotatingFileHandler
from config import Config

def setup_logger():
    logger = logging.getLogger("LLMChatbot")
    logger.setLevel(logging.DEBUG if Config.DEBUG_MODE else logging.INFO)
    
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    file_handler = RotatingFileHandler('chatbot.log', maxBytes=1000000, backupCount=5)
    file_handler.setFormatter(formatter)
    
    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    
    return logger

logger = setup_logger()

# security.py
import re
from cryptography.fernet import Fernet
from config import Config

class SecurityManager:
    def __init__(self):
        self.cipher_suite = Fernet(Config.ENCRYPTION_KEY.encode())

    def sanitize_input(self, user_input):
        # Remove any potential harmful characters
        return re.sub(r'[^\w\s.,!?]', '', user_input)

    def encrypt_data(self, data):
        return self.cipher_suite.encrypt(data.encode())

    def decrypt_data(self, encrypted_data):
        return self.cipher_suite.decrypt(encrypted_data).decode()

# llm_service.py
import openai
from config import Config
from logger import logger

class LLMService:
    def __init__(self):
        openai.api_key = Config.OPENAI_API_KEY

    def generate_response(self, prompt):
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150
            )
            return response.choices[0].message['content']
        except openai.error.OpenAIError as e:
            logger.error(f"OpenAI API error: {str(e)}")
            raise

# prompt_manager.py
class PromptManager:
    def __init__(self):
        self.base_prompt = "You are a helpful assistant. Respond to the following message concisely:"

    def create_prompt(self, user_message, context):
        return f"{self.base_prompt}\n\nContext:\n{context}\n\nUser: {user_message}\nAssistant:"

# context_manager.py
from config import Config
from security import SecurityManager

class ContextManager:
    def __init__(self, security_manager):
        self.conversation_history = []
        self.max_context_length = Config.MAX_CONTEXT_LENGTH
        self.security_manager = security_manager

    def add_message(self, role, content):
        if role == "user":
            content = self.security_manager.encrypt_data(content)
        self.conversation_history.append({"role": role, "content": content})
        if len(self.conversation_history) > self.max_context_length:
            self.conversation_history.pop(0)

    def get_context(self):
        decrypted_history = []
        for msg in self.conversation_history:
            if msg['role'] == "user":
                decrypted_content = self.security_manager.decrypt_data(msg['content'])
                decrypted_history.append(f"User: {decrypted_content}")
            else:
                decrypted_history.append(f"Assistant: {msg['content']}")
        return "\n".join(decrypted_history)

# chatbot.py
from llm_service import LLMService
from prompt_manager import PromptManager
from context_manager import ContextManager
from security import SecurityManager
from logger import logger

class Chatbot:
    def __init__(self):
        self.llm_service = LLMService()
        self.prompt_manager = PromptManager()
        self.security_manager = SecurityManager()
        self.context_manager = ContextManager(self.security_manager)

    def process_message(self, user_message):
        try:
            logger.info(f"Processing user message: {user_message}")
            sanitized_input = self.security_manager.sanitize_input(user_message)
            context = self.context_manager.get_context()
            prompt = self.prompt_manager.create_prompt(sanitized_input, context)
            response = self.llm_service.generate_response(prompt)
            self.context_manager.add_message("user", sanitized_input)
            self.context_manager.add_message("assistant", response)
            logger.info(f"Generated response: {response}")
            return response
        except Exception as e:
            logger.error(f"Error processing message: {str(e)}", exc_info=True)
            return "申し訳ありません。エラーが発生しました。後ほど再度お試しください。"

# main.py
from chatbot import Chatbot

def main():
    chatbot = Chatbot()
    print("LLMベースのチャットボットを起動しました。'終了'と入力すると終了します。")
    
    while True:
        user_input = input("あなた: ")
        if user_input.lower() == '終了':
            print("チャットボットを終了します。")
            break
        
        response = chatbot.process_message(user_input)
        print(f"ボット: {response}")

if __name__ == "__main__":
    main()
