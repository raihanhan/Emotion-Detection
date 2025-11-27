from PyQt6.QtWidgets import QWidget, QVBoxLayout, QListWidget, QListWidgetItem, QLabel
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFont
from config import EMOTION_COLORS

class ChatWidget(QWidget):
    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Live Chat Messages with Emotion Detection")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        title.setFont(font)
        layout.addWidget(title)
        
        # Chat list
        self.chat_list = QListWidget()
        layout.addWidget(self.chat_list)
        
        self.setLayout(layout)
    
    def add_message(self, message_data):
        """Add message to chat list"""
        author = message_data['author']
        text = message_data['text']
        emotion = message_data['emotion']
        confidence = message_data['confidence']
        
        # Format message
        display_text = f"[{author}] ({emotion} - {confidence:.0%}): {text}"
        
        item = QListWidgetItem(display_text)
        
        # Set color based on emotion
        color = EMOTION_COLORS.get(emotion, "#FFFFFF")
        item.setBackground(QColor(color))
        
        self.chat_list.addItem(item)
        self.chat_list.scrollToBottom()
