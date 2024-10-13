import openai
import json

# OpenAI APIキーを設定（実際の使用時は環境変数から読み込むなど、セキュアな方法で管理してください）
openai.api_key = 'your-api-key-here'

def advanced_nlu_system(user_input):
    # システムプロンプトの定義
    system_prompt = """
    あなたは高度なNLUシステムです。ユーザーの入力を解析し、以下のタスクを実行してください：
    1. ユーザーの意図（インテント）を特定する
    2. 関連する実体（エンティティ）を抽出する

    インテントは以下のカテゴリーの一つである必要があります：
    - greeting: 挨拶
    - weather_inquiry: 天気の問い合わせ
    - booking: 予約
    - information_request: 情報の要求
    - unknown: 上記のカテゴリーに当てはまらない場合

    実体は以下のカテゴリーを含む場合があります（これらに限定されません）：
    - date: 日付
    - time: 時間
    - location: 場所
    - person_count: 人数
    - restaurant: レストラン名
    - weather_condition: 天気の状態

    結果は以下の形式のJSONで返してください：
    {
        "intent": "インテントの名前",
        "entities": {
            "エンティティ名": "抽出された値",
            ...
        }
    }
    """

    # Few-shot学習のための例
    few_shot_examples = [
        {"role": "user", "content": "こんにちは！"},
        {"role": "assistant", "content": '{"intent": "greeting", "entities": {}}'},
        {"role": "user", "content": "明日の東京の天気はどうですか？"},
        {"role": "assistant", "content": '{"intent": "weather_inquiry", "entities": {"date": "明日", "location": "東京"}}'},
        {"role": "user", "content": "来週金曜日の夜7時にグランドレストランで4人分のテーブルを予約したいです。"},
        {"role": "assistant", "content": '{"intent": "booking", "entities": {"date": "来週金曜日", "time": "夜7時", "restaurant": "グランドレストラン", "person_count": "4人"}}'},
        {"role": "user", "content": "新宿駅からの道順を教えてください。"},
        {"role": "assistant", "content": '{"intent": "information_request", "entities": {"location": "新宿駅"}}'}
    ]

    # メッセージの構築
    messages = [
        {"role": "system", "content": system_prompt},
        *few_shot_examples,
        {"role": "user", "content": user_input}
    ]

    # OpenAI APIを使用してレスポンスを生成
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=messages,
        temperature=0.7,  # クリエイティビティのバランスを調整
        max_tokens=150    # 応答の長さを制限
    )

    # 生成されたレスポンスをJSONとしてパース
    try:
        result = json.loads(response.choices[0].message['content'])
        return result
    except json.JSONDecodeError:
        return {"intent": "error", "entities": {}, "error": "Invalid JSON response"}

# テスト用の入力例
test_inputs = [
    "おはようございます！",
    "明後日の大阪の天気予報を教えてください。",
    "来月15日に青山レストランで2人分のディナーを予約したいです。",
    "東京タワーの営業時間は？",
    "私の名前はジョンです。"
]

# テスト実行
for input_text in test_inputs:
    print(f"Input: {input_text}")
    result = advanced_nlu_system(input_text)
    print(f"Output: {json.dumps(result, ensure_ascii=False, indent=2)}")
    print()

# 注意: このコードを実行するには、有効なOpenAI APIキーが必要です。
# また、APIの使用にはコストがかかる場合があります。
