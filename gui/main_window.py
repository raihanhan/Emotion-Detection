from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLineEdit, QPushButton, QLabel, QTabWidget, QMessageBox
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QIcon

from .chat_widget import ChatWidget
from .stats_widget import StatsWidget
from youtube.live_chat_fetcher import YouTubeLiveChatFetcher
from models.emotion_predictor import EmotionPredictor
from config import WINDOW_WIDTH, WINDOW_HEIGHT

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("🎥 YouTube Live Chat Emotion Detection")
        self.setGeometry(100, 100, WINDOW_WIDTH, WINDOW_HEIGHT)
        
        self.predictor = EmotionPredictor()
        self.fetcher = YouTubeLiveChatFetcher()
        
        self.chat_widget = ChatWidget()
        self.stats_widget = StatsWidget()
        
        self.init_ui()
    
    def init_ui(self):
        """Initialize UI"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Input section
        input_layout = QHBoxLayout()
        
        label = QLabel("Video ID:")
        input_layout.addWidget(label)
        
        self.video_id_input = QLineEdit()
        self.video_id_input.setPlaceholderText("Masukkan YouTube Video ID...")
        input_layout.addWidget(self.video_id_input)
        
        self.start_btn = QPushButton("▶️ Mulai Monitor")
        self.start_btn.clicked.connect(self.start_monitoring)
        input_layout.addWidget(self.start_btn)
        
        self.stop_btn = QPushButton("⏹️ Hentikan")
        self.stop_btn.clicked.connect(self.stop_monitoring)
        self.stop_btn.setEnabled(False)
        input_layout.addWidget(self.stop_btn)
        
        main_layout.addLayout(input_layout)
        
        # Tabs for chat and statistics
        tabs = QTabWidget()
        tabs.addTab(self.chat_widget, "💬 Live Chat")
        tabs.addTab(self.stats_widget, "📊 Statistik Emosi")
        main_layout.addWidget(tabs)
        
        central_widget.setLayout(main_layout)
    
    def start_monitoring(self):
        """Start monitoring YouTube live chat"""
        video_id = self.video_id_input.text().strip()
        
        if not video_id:
            QMessageBox.warning(self, "Error", "Masukkan Video ID!")
            return
        
        try:
            success = self.fetcher.start_monitoring(
                video_id,
                self.on_new_messages
            )
            
            if success:
                self.start_btn.setEnabled(False)
                self.stop_btn.setEnabled(True)
                self.video_id_input.setEnabled(False)
                QMessageBox.information(self, "Success", "Monitoring dimulai!")
            else:
                QMessageBox.critical(self, "Error", "Gagal connect ke live chat")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error: {str(e)}")
    
    def stop_monitoring(self):
        """Stop monitoring"""
        self.fetcher.stop_monitoring()
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.video_id_input.setEnabled(True)
        QMessageBox.information(self, "Info", "Monitoring dihentikan!")
    
    def on_new_messages(self, messages):
        """Handle new messages from YouTube chat"""
        for msg in messages:
            emotion, confidence = self.predictor.predict_emotion(msg['text'])
            
            chat_item = {
                'author': msg['author'],
                'text': msg['text'],
                'emotion': emotion,
                'confidence': confidence
            }
            
            self.chat_widget.add_message(chat_item)
            self.stats_widget.add_emotion(emotion)
