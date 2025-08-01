# basic_chat.py
import ollama

def simple_chat():
    """基本的なチャット機能"""
    # model_name = "tinyllama"  # または "llama3.2:3b"
    # model_name = "llama3.2:3b"  
    model_name = "llama3.1:8b"  
    
    print(f"モデル '{model_name}' との対話を開始します")
    print("終了するには 'quit' と入力してください\n")
    
    while True:
        user_input = input("あなた: ")
        
        if user_input.lower() == 'quit':
            print("チャットを終了します")
            break
        
        try:
            # Ollamaに質問を送信
            response = ollama.chat(
                model=model_name,
                messages=[
                    {
                        'role': 'user',
                        'content': user_input,
                    },
                ],
            )
            
            # 回答を表示
            print(f"AI: {response['message']['content']}\n")
            
        except Exception as e:
            print(f"エラーが発生しました: {e}")
            print("Ollamaサーバーが起動しているか確認してください\n")

if __name__ == "__main__":
    simple_chat()