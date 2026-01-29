class SentimentDashboard:
    """
    The 'Face' of the project. It takes processed data and 
    formats it for the user to see.
    """
    def __init__(self, analyzer):
        # We 'inject' the analyzer here so the dashboard 
        # knows how to interpret scores.
        self.analyzer = analyzer

    def display_report(self, subreddit, comments):
        print("\n" + "="*30)
        print(f"📊 REPORT FOR r/{subreddit}")
        print("="*30)

        if not comments:
            print("❌ No data to display.")
            return

        # Calculate results using our 'Brain' (the analyzer)
        avg_score = self.analyzer.analyze_batch(comments)

        print(f"Total Comments Analyzed: {len(comments)}")
        print(f"Average Sentiment: {avg_score:.2f}")
        
        # Logic to choose an emoji based on score
        if avg_score > 0.1:
            sentiment_text = "POSITIVE 😊"
        elif avg_score < -0.1:
            sentiment_text = "NEGATIVE 😠"
        else:
            sentiment_text = "NEUTRAL 😐"

        print(f"Overall Vibe: {sentiment_text}")
        print("="*30 + "\n")