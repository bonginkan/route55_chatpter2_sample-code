# style.css サンプルソース

以下は、チャットボットインターフェース用の `app/static/css/style.css` ファイルのサンプルコードです：

```css
body {
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
    background-color: #f0f0f0;
}

.chat-container {
    width: 80%;
    max-width: 600px;
    height: 80vh;
    border: 1px solid #ddd;
    border-radius: 8px;
    display: flex;
    flex-direction: column;
    background-color: white;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.chat-messages {
    flex-grow: 1;
    overflow-y: auto;
    padding: 20px;
}

.message {
    margin-bottom: 15px;
    padding: 10px;
    border-radius: 20px;
    max-width: 70%;
}

.user {
    background-color: #007bff;
    color: white;
    align-self: flex-end;
    margin-left: auto;
}

.bot {
    background-color: #f1f0f0;
    color: black;
    align-self: flex-start;
}

form {
    display: flex;
    padding: 20px;
    border-top: 1px solid #ddd;
}

input[type="text"] {
    flex-grow: 1;
    padding: 10px;
    border: 1px solid #ddd;
    border-radius: 20px;
    font-size: 16px;
}

button {
    padding: 10px 20px;
    margin-left: 10px;
    background-color: #007bff;
    color: white;
    border: none;
    border-radius: 20px;
    cursor: pointer;
    font-size: 16px;
    transition: background-color 0.3s;
}

button:hover {
    background-color: #0056b3;
}

@media (max-width: 600px) {
    .chat-container {
        width: 100%;
        height: 100vh;
        border-radius: 0;
    }
}
```

このCSSは以下の特徴を持っています：

1. レスポンシブデザイン: 様々な画面サイズに対応します。
2. フレックスボックスレイアウト: チャットコンテナとメッセージの配置に使用しています。
3. ユーザーとボットのメッセージの区別: 異なる背景色とアライメントを使用しています。
4. スクロール可能なメッセージエリア: 長い会話をサポートします。
5. スタイリッシュな入力フォーム: ユーザーフレンドリーなデザインです。
6. ホバーエフェクト: ボタンにインタラクティブな要素を追加しています。

このCSSを適用することで、見やすく使いやすいチャットインターフェースを実現できます。必要に応じて、色やサイズなどを調整してプロジェクトに最適化してください。

