import threading
import time
from typing import Callable, Optional
from googleapiclient.discovery import build
from config import YOUTUBE_API_KEY

class YouTubeLiveChatFetcher:
    def __init__(self, api_key: str = YOUTUBE_API_KEY):
        self.youtube = build('youtube', 'v3', developerKey=api_key)
        self.live_chat_id = None
        self.is_running = False
        self.fetch_callback: Optional[Callable] = None
        self.next_page_token = None
        self.thread = None
    
    def get_live_stream_id(self, channel_id: str):
        """Get live stream ID from channel"""
        try:
            request = self.youtube.search().list(
                part='snippet',
                channelId=channel_id,
                type='video',
                eventType='live',
                maxResults=1
            )
            response = request.execute()
            
            if response['items']:
                return response['items']['id']['videoId']
            return None
        except Exception as e:
            print(f"Error getting live stream: {e}")
            return None
    
    def get_live_chat_id(self, video_id: str):
        """Get live chat ID dari video ID"""
        try:
            request = self.youtube.videos().list(
                part='liveStreamingDetails',
                id=video_id
            )
            response = request.execute()
            
            if response['items']:
                details = response['items'].get('liveStreamingDetails', {})
                return details.get('activeLiveChatId')
            return None
        except Exception as e:
            print(f"Error getting live chat ID: {e}")
            return None
    
    def fetch_chat_messages(self):
        """Fetch live chat messages"""
        if not self.live_chat_id:
            return []
        
        try:
            request = self.youtube.liveChatMessages().list(
                liveChatId=self.live_chat_id,
                part='snippet',
                pageToken=self.next_page_token,
                maxResults=2000
            )
            response = request.execute()
            
            self.next_page_token = response.get('nextPageToken')
            
            messages = []
            for item in response.get('items', []):
                snippet = item['snippet']
                messages.append({
                    'author': snippet['authorDisplayName'],
                    'text': snippet['displayMessage'],
                    'timestamp': snippet['publishedAt']
                })
            
            return messages
        except Exception as e:
            print(f"Error fetching messages: {e}")
            return []
    
    def start_monitoring(self, video_id: str, callback: Callable):
        """Start monitoring live chat"""
        self.live_chat_id = self.get_live_chat_id(video_id)
        
        if not self.live_chat_id:
            print("Could not get live chat ID")
            return False
        
        self.fetch_callback = callback
        self.is_running = True
        self.thread = threading.Thread(target=self._monitoring_loop, daemon=True)
        self.thread.start()
        return True
    
    def _monitoring_loop(self):
        """Background monitoring loop"""
        while self.is_running:
            messages = self.fetch_chat_messages()
            if messages and self.fetch_callback:
                self.fetch_callback(messages)
            time.sleep(2)  # Fetch every 2 seconds
    
    def stop_monitoring(self):
        """Stop monitoring"""
        self.is_running = False
        if self.thread:
            self.thread.join(timeout=5)
