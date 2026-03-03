import akshare as ak
import pandas as pd
import sys
import datetime

def get_stock_code(name):
    """
    Try to find stock code for a given name.
    """
    try:
        # ak.stock_info_a_code_name() returns a dataframe with 'code' and 'name'
        stock_info = ak.stock_info_a_code_name()
        
        # Try exact match first
        match = stock_info[stock_info['name'] == name]
        if not match.empty:
            return match.iloc[0]['code']
        
        # Try contains
        match = stock_info[stock_info['name'].str.contains(name)]
        if not match.empty:
            # Return the first match, but maybe warn?
            # For simplicity, return first.
            return match.iloc[0]['code']
            
        return None
    except Exception as e:
        # print(f"Error finding stock code: {e}", file=sys.stderr)
        return None

def get_company_news(code):
    try:
        news_df = ak.stock_news_em(symbol=code)
        return news_df.head(15) # Get top 15 news
    except Exception as e:
        # print(f"Error fetching news for {code}: {e}", file=sys.stderr)
        return pd.DataFrame()

def get_industry(code):
    try:
        info = ak.stock_individual_info_em(symbol=code)
        # info is a dataframe with 'item', 'value'
        industry_row = info[info['item'] == '行业']
        if not industry_row.empty:
            return industry_row.iloc[0]['value']
        return "Unknown"
    except:
        return "Unknown"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python fetch_news.py <stock_name_or_code>")
        sys.exit(1)
        
    query = sys.argv[1]
    
    # Check if it's a code (digits and length usually 6)
    code = None
    name = query
    if query.isdigit() and len(query) >= 6:
        code = query
        name = "Unknown Name" 
    else:
        code = get_stock_code(query)
        
    if not code:
        print(f"Error: Could not find stock code for '{query}'")
        sys.exit(1)
        
    print(f"# Analysis Data for Stock: {name} (Code: {code})")
    
    industry = get_industry(code)
    print(f"**Industry:** {industry}")
    
    print("\n## Company News (Recent)")
    news = get_company_news(code)
    if not news.empty:
        # Columns: '关键词', '新闻标题', '新闻内容', '发布时间', '文章来源', '新闻链接'
        for index, row in news.iterrows():
            title = row.get('新闻标题', 'No Title')
            date = row.get('发布时间', 'No Date')
            url = row.get('新闻链接', '')
            content = str(row.get('新闻内容', ''))[:200].replace('\n', ' ') + "..."
            
            print(f"- **{date}**: [{title}]({url})")
            # content is often empty in the list view, usually need detail page, 
            # but title is often descriptive enough for initial scan.
            # If content is available, print it.
            if content and content.strip() != "...":
                 print(f"  > {content}")
    else:
        print("No recent news found via AkShare.")
