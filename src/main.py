import os
import requests
from dotenv import load_dotenv
from anthropic import Anthropic
import google.generativeai as genai

# 載入環境變數
load_dotenv(override=True)

# --- 配置雙核大腦 ---
# 1. 喚醒情報總監 (Gemini)
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
gemini_model = genai.GenerativeModel('gemini-1.5-pro')

# 2. 喚醒首席操盤手 (Claude)
claude_client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def get_binance_data():
    """感測器：獲取最新的 BTC/USDT 1小時 K線數據"""
    print("⏳ 正在連接幣安感測器獲取市場數據...")
    url = "https://api.binance.com/api/v3/klines"
    params = {"symbol": "BTCUSDT", "interval": "1h", "limit": 5}
    try:
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            formatted_data = "最近 5 小時的 K 線數據 (開盤, 最高, 最低, 收盤):\n"
            for k in data:
                formatted_data += f"- 開:{k[1]}, 高:{k[2]}, 低:{k[3]}, 收:{k[4]}\n"
            return formatted_data
        else:
            print("❌ 獲取幣安數據失敗")
            return None
    except Exception as e:
        print(f"❌ 幣安連線發生錯誤: {e}")
        return None

def get_market_sentiment():
    """情報總監 Gemini 的任務：分析市場外部環境"""
    print("🕵️ 情報總監 Gemini 正在掃描全球加密貨幣情緒...")
    prompt = "請簡短分析目前加密貨幣市場的宏觀情緒（例如：聯準會政策、近期重大新聞、市場貪婪恐慌），並給出一份 50 字內的簡報。"
    try:
        response = gemini_model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"情報蒐集失敗: {e}"

def chief_trader_decision(kline_data, sentiment_report):
    """首席操盤手 Claude 的任務：綜合量化與質化數據做出決策"""
    print("🧠 首席操盤手 Claude 正在整合價格與情緒進行邏輯推理...")
    prompt = f"""
    你是量化基金首席操盤手。
    【情報總監提供的市場情緒】：\n{sentiment_report}
    
    【感測器傳回的 K 線數據】：\n{kline_data}
    
    請綜合以上「情緒」與「價格」，給出最終決策：
    1. 動作 (BUY/SELL/HOLD)
    2. 理由 (請說明情緒如何影響了你的價格判斷，字數 100 字以內)
    """
    try:
        message = claude_client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=300,
            temperature=0.1,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text
    except Exception as e:
        return f"決策出錯: {e}"

def manager_risk_control(decision_text, current_price):
    """主管：執行 2% 風控並發送 Discord"""
    print("🏢 主管正在進行最後風控檢查...")
    risk_percent = 0.02
    final_report = f"🎯 **Hermes Agent 雙核決策報告**\n\n"
    
    if "BUY" in decision_text.upper():
        sl = current_price * (1 - risk_percent)
        final_report += f"✅ **決策：做多**\n💰 當前價格：{current_price}\n🛑 2% 停損位：{sl:.2f}\n"
    elif "SELL" in decision_text.upper():
        sl = current_price * (1 + risk_percent)
        final_report += f"🚨 **決策：做空**\n💰 當前價格：{current_price}\n🛑 2% 停損位：{sl:.2f}\n"
    else:
        final_report += f"⏸️ **決策：觀望 (HOLD)**\n💰 當前價格：{current_price}\n"
        
    final_report += f"\n📝 **深度分析內容**：\n{decision_text}"
    
    # 發送到 Discord
    webhook_url = os.getenv("DISCORD_WEBHOOK_URL")
    if webhook_url:
        try:
            requests.post(webhook_url, json={"content": final_report})
            print("📲 雙核深度報告已成功推送到 Discord！")
        except Exception as e:
            print(f"❌ Discord 發送失敗: {e}")

if __name__ == "__main__":
    print("🚀 === Hermes Agent 雙核多智能體系統啟動 ===\n")
    
    k_text = get_binance_data()
    
    if k_text:
        # 自動抓取最後一個收盤價供風控使用
        cur_price = float(k_text.strip().split("收:")[-1])
        
        # 啟動雙核運算
        sentiment = get_market_sentiment()
        decision = chief_trader_decision(k_text, sentiment)
        manager_risk_control(decision, cur_price)

    print("\n=== 任務執行完畢 ===")