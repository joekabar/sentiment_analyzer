import os
import praw
from dotenv import load_dotenv

class RedditFetcher:
    """
    A class to handle all communication with the Reddit API.
    """
    def __init__(self):
        # We wrap this in a 'try' block. 
        # It's like saying: "Try to do this, but if you fail, don't just crash."
        try:
            self.reddit = praw.Reddit(
                client_id=os.getenv("REDDIT_CLIENT_ID"),
                client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
                user_agent=os.getenv("REDDIT_USER_AGENT")
            )
            # This line checks if the login actually worked
            self.reddit.user.me() 
            print("Successfully connected to Reddit!")
            
        except Exception as e:
            print(f"Login failed! Error: {e}")
            self.reddit = None


        
    def fetcher_latest_comments(self, subreddit_name, limit=10):
        """
        Docstring for fetcher_latest_comments
        
        :param self: Description
        :param subreddit_name: Description
        :param limit: Description
        A method to get the newest comments from a specific subreddit.
        """
        subreddit = self.reddit.subreddit(subreddit_name)
        comments = []

        for comments in subreddit.comments(limit=limit):
            comments.append(comment.body)
            
        return comments