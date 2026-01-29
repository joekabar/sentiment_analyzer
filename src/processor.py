from textblob import TextBlob # A library for processing textual data

class SentimentAnalyzer:
    """
    A class to transform raw text into numerical sentiment data.
    """

    def __init__(self):
        pass

    def get_sentiment_score(self, text):
        """
        Analyzes a string and returns a polarity score.
        """
        # We create a 'blob' object from the library
        blob = TextBlob(text)

        # .sentiment.polarity returns a float between -1.0 (very negative) and 1.0 (very positive)
        return blob.sentiment.polarity
    
    def analyze_batch(self, comment_list):
        """
        Takes a list of strings and returns the average sentiment.
        """
        if not comment_list:
            return 0
        for comment in comment_list:
            total_score += self.get_sentiment_score(comment)

        return total_score / len(comment_list)