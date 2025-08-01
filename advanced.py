# advanced_chat.py
import ollama
import json

class OllamaChat:
    def __init__(self, model_name="tinyllama"):
        self.model_name = model_name
        self.conversation_history = []
    
    def chat_with_history(self, user_input):
        """会話履歴を保持しながらチャット"""
        # ユーザーメッセージを履歴に追加
        self.conversation_history.append({
            'role': 'user',
            'content': user_input
        })
        
        try:
            # Ollamaに履歴を含めて送信
            response = ollama.chat(
                model=self.model_name,
                messages=self.conversation_history,
                options={
                    'temperature': 0.7,  # 創造性の調整（0-1）
                    'top_p': 0.9,       # 応答の多様性
                    'num_predict': 100  # 最大トークン数（軽量PC用に制限）
                }
            )
            
            ai_response = response['message']['content']
            
            # AI応答を履歴に追加
            self.conversation_history.append({
                'role': 'assistant',
                'content': ai_response
            })
            
            return ai_response
            
        except Exception as e:
            return f"エラー: {e}"
    
    def save_conversation(self, filename="conversation.json"):
        """会話を保存"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.conversation_history, f, ensure_ascii=False, indent=2)
        print(f"会話を {filename} に保存しました")
    
    def clear_history(self):
        """会話履歴をクリア"""
        self.conversation_history = []
        print("会話履歴をクリアしました")

def main():
    # チャットインスタンスを作成
    chat = OllamaChat("tinyllama")  # モデル名を変更可能
    
    print("高度なチャット機能を開始します")
    print("コマンド:")
    print("  quit - 終了")
    print("  save - 会話を保存")
    print("  clear - 履歴をクリア")
    print("  history - 履歴を表示")
    print()
    
    while True:
        user_input = input("あなた: ")
        
        if user_input.lower() == 'quit':
            break
        elif user_input.lower() == 'save':
            chat.save_conversation()
            continue
        elif user_input.lower() == 'clear':
            chat.clear_history()
            continue
        elif user_input.lower() == 'history':
            print("\n=== 会話履歴 ===")
            for msg in chat.conversation_history:
                role = "あなた" if msg['role'] == 'user' else "AI"
                print(f"{role}: {msg['content']}")
            print("================\n")
            continue
        
        # AI応答を取得
        response = chat.chat_with_history(user_input)
        print(f"AI: {response}\n")

if __name__ == "__main__":
    main()