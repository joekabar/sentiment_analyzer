"""from fetcher import RedditFetcher
from processor import SentimentAnalyzer
from dashboard import SentimentDashboard
import os

def main():
    if not os.getenv("REDDIT_CLIENT_ID"):
        print("❌ ERROR: REDDIT_CLIENT_ID not found. Did you forget your .env file?")
        return # This stops the program safely
    
    # 1. Setup the 'Workers'
    fetcher = RedditFetcher()
    analyzer = SentimentAnalyzer()
    
    # 2. Setup the 'Face' and give it the analyzer
    dash = SentimentDashboard(analyzer)

    # 3. Execution
    target = input("Which subreddit should we analyze? ")
    
    # Fetch the raw data
    data = fetcher.fetcher_latest_comments(target, limit=15)
    
    # Tell the dashboard to show the report
    dash.display_report(target, data)

if __name__ == "__main__":
    main()

""" 
import os
from fetcher import RedditFetcher
from processor import SentimentAnalyzer

def main():
    # 1. Initialize our Classes (The Setup)
    print("---Initializing System---")
    
    if not os.getenv("REDDIT_CLIENT_ID"):
        print("❌ ERROR: REDDIT_CLIENT_ID not found. Did you forget your .env file?")
        return # This stops the program safely
    
    fetcher = RedditFetcher()
    analyzer = SentimentAnalyzer()

    # 2. Ask the user for a topic
    topic = input("Enter a subreddit (e.g. technology): ")

    # 3. Use the Fetcher 
    print(f"Fetching data from r/{topic}")
    raw_comments = fetcher.fetch_latest_comments(topic, limit=5)

    # 4. Use the Analyzer (The 'Brain')
    print("Analyzing sentiment...")
    if raw_comments:
        average_score = analyzer.analyze_batch(raw_comments)

        # 5. Show results (The 'Face')
        print(f"\nResults for r/{topic}: ")
        print(f"Average Sentiment Score: {average_score:.2f}")

        if average_score > 0:
            print("Status: The community is feeling Positive! 😊")
        elif average_score < 0:
            print("Status: The community is feeling Negative! 😠")
        else:
            print("Status: The community is Neutral. 😐")
    else:
        print("No comments found. Check the subreddit name!") 
if __name__ == "__main__":
# This line tells Python: "Only run this if I am the main file being clicked."
    main()   
