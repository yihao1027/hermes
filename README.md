# 🚀 Hermes Lite - 雙核多智能體量化交易系統

![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue)
![Architecture](https://img.shields.io/badge/Architecture-Multi--Agent-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

## 📖 專案簡介
本專案為一個自動化的加密貨幣（BTC/USDT）交易輔助決策系統。有別於傳統單一指標或單一 AI 模型的盲點，本系統採用 **「異構多智能體架構（Heterogeneous Multi-Agent System）」**，將質化情緒與量化數據分離處理，以模擬真實基金公司的決策流程。

## 🧠 雙核大腦架構
系統核心由兩大頂級 AI 模型分工協作：
1. **情報總監 (Google Gemini 1.5 Pro)**：負責掃描總體經濟環境與市場情緒，產出質化分析簡報。
2. **首席操盤手 (Anthropic Claude 3.5 Sonnet)**：接收 Binance API 的即時 1H K線數據，並融合情報總監的情緒報告，進行最終的價格邏輯推演與交易方向判定（BUY/SELL/HOLD）。

## 🛡️ 核心功能與風控機制
* **實時數據流**：串接 Binance REST API 獲取即時市場深度與歷史 K 線。
* **絕對風控紀律**：內建「單筆最高 2% 虧損」的硬性停損計算器，不受 AI 幻覺影響。
* **雲端通訊推播**：決策完成後，透過 Webhook 自動將圖文並茂的深度分析報告推播至 Discord 頻道。

## 🛠️ 技術棧 (Tech Stack)
* **語言**：Python 3
* **核心套件**：`requests`, `google-generativeai`, `anthropic`, `python-dotenv`
* **版本控制**：Git & GitHub (嚴格執行 `.gitignore` 保護 API 金鑰)

## 💡