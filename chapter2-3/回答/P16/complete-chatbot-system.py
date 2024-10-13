# app.py
from flask import Flask, request, jsonify, render_template
import openai

app = Flask(__name__)

# OpenAI APIキーの設定（実際の使用時は環境変数から読み込むなどのセキュアな方法を使用してください）
openai.api_key = 'your-api-key-here'

class ContextManager:
    def __init__(self):
        self.conversation_history = []

    def add_message(self, role, content):
        self.conversation_history.append({"role": role, "content": content})
        # 履歴が長すぎる場合、古いメッセージを削除
        if len(self.conversation_history) > 10:
            self.conversation_history.pop(0)

    def get_context(self):
        return self.conversation_history

context_manager = ContextManager()

def process_message(user_message):
    # コンテキストの取得
    context = context_manager.get_context()
    
    # LLMへの問い合わせ
    messages = [
        {"role": "system", "content": "You are a helpful assistant."}
    ] + context + [
        {"role": "user", "content": user_message}
    ]
    
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages
        )
        ai_message = response.choices[0].message['content']
        
        # コンテキストの更新
        context_manager.add_message("user", user_message)
        context_manager.add_message("assistant", ai_message)
        
        return ai_message
    except Exception as e:
        print(f"Error in processing message: {e}")
        return "申し訳ありません。エラーが発生しました。もう一度お試しください。"

@app.route('/')
def index():
    return render_template('chat.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json['message']
    response = process_message(user_message)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)

# templates/chat.html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>チャットボット</title>
    <style>
        #chat-container {
            width: 400px;
            height: 500px;
            border: 1px solid #ccc;
            overflow-y: scroll;
            padding: 10px;
            margin-bottom: 10px;
        }
        #user-input {
            width: 300px;
            padding: 5px;
        }
        button {
            padding: 5px 10px;
        }
    </style>
</head>
<body>
    <div id="chat-container"></div>
    <input type="text" id="user-input" placeholder="メッセージを入力">
    <button onclick="sendMessage()">送信</button>

    <script>
        function sendMessage() {
            const userInput = document.getElementById('user-input');
            const chatContainer = document.getElementById('chat-container');
            const message = userInput.value;
            
            if (message.trim() === '') return;

            chatContainer.innerHTML += `<p><strong>You:</strong> ${message}</p>`;
            userInput.value = '';

            fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message }),
            })
            .then(response => response.json())
            .then(data => {
                chatContainer.innerHTML += `<p><strong>Bot:</strong> ${data.response}</p>`;
                chatContainer.scrollTop = chatContainer.scrollHeight;
            })
            .catch((error) => {
                console.error('Error:', error);
                chatContainer.innerHTML += `<p><strong>Error:</strong> メッセージの送信中にエラーが発生しました。</p>`;
            });
        }

        // Enterキーでメッセージを送信
        document.getElementById('user-input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    </script>
</body>
</html>
