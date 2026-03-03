---
name: a-share-news-analyzer
description: Analyzes A-share market sentiment by aggregating mainstream media reports and industry news to provide investment advice. Use when the user asks for news-based analysis, message-face (消息面) analysis, or investment advice for a specific A-share stock based on current events.
---

# A-Share News Analyzer

## Overview

This skill helps you analyze A-share stocks by gathering and interpreting news from mainstream media and industry sources. It focuses on "message face" (消息面) analysis to provide investment advice.

## Workflow

### 1. Data Collection

1.  **Identify Stock**: Extract the stock name or code from the user's request.
2.  **Fetch Financial News**: Run the bundled script to get specific company news and industry classification.
    ```bash
    python scripts/fetch_news.py "<stock_name_or_code>"
    ```
3.  **Broaden Search (Mainstream & Industry)**:
    - Use the `WebSearch` tool to find recent mainstream media reports about the company.
      - Query: `"<stock_name>" 最新新闻 深度报道`
    - Use the `WebSearch` tool to find recent industry news (using the industry found by the script).
      - Query: `"<industry_name>" 行业 最新消息 政策 趋势`

### 2. Analysis

Analyze the gathered information focusing on:

-   **Sentiment**: Is the news generally positive (利好), negative (利空), or neutral?
-   **Credibility**: Prioritize mainstream media and official announcements.
-   **Impact**:
    -   **Company Specific**: Earnings, contracts, legal issues, product launches.
    -   **Industry Wide**: Government policies, commodity prices, competitor actions.

### 3. Generate Report

Construct a report with the following structure:

#### 1. News Summary (消息面汇总)
-   **Company News**: Bullet points of key recent events.
-   **Industry Context**: Key industry trends or policy changes affecting the sector.

#### 2. Sentiment Analysis (情绪面分析)
-   **Market Sentiment**: Current market attitude towards this stock/sector.
-   **Key Drivers**: What is driving the price/sentiment right now?

#### 3. Investment Advice (投资建议)
-   **Short Term (短期)**: Trading advice based on immediate news/sentiment (e.g., "Watch for volatility due to X").
-   **Medium Term (中期)**: Trend analysis based on industry cycle and company progress.
-   **Long Term (长期)**: Fundamental outlook based on strategic position and industry growth.

## Guidelines

-   **Be Objective**: Distinguish between facts and rumors.
-   **Risk Warning**: Always include a disclaimer that this is for information purposes and not financial advice.
-   **Language**: Use professional financial terminology (e.g., 资金流向, 政策利好, 估值修复) but explain clearly.
