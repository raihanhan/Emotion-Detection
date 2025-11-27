from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QProgressBar
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from collections import defaultdict
from config import EMOTION_COLORS

class StatsWidget(QWidget):
    def __init__(self):
        super().__init__()
        
        self.emotion_counts = defaultdict(int)
        
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Emotion Statistics")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        title.setFont(font)
        layout.addWidget(title)
        
        # Emotion bars
        self.emotion_labels = {}
        self.emotion_bars = {}
        
        emotions = ['joy', 'love', 'anger', 'fear', 'neutral']
        
        for emotion in emotions:
            # Label
            label = QLabel(f"{emotion}: 0")
            layout.addWidget(label)
            self.emotion_labels[emotion] = label
            
            # Progress bar
            bar = QProgressBar()
            bar.setStyleSheet(f"""
                QProgressBar {{
                    border: 1px solid #ddd;
                    border-radius: 5px;
                    text-align: center;
                    background-color: #f0f0f0;
                }}
                QProgressBar::chunk {{
                    background-color: {EMOTION_COLORS[emotion]};
                }}
            """)
            layout.addWidget(bar)
            self.emotion_bars[emotion] = bar
        
        layout.addStretch()
        self.setLayout(layout)
    
    def add_emotion(self, emotion):
        """Add emotion count"""
        if emotion:
            self.emotion_counts[emotion] += 1
            self.update_stats()
    
    def update_stats(self):
        """Update statistics display"""
        total = sum(self.emotion_counts.values())
        
        if total == 0:
            return
        
        for emotion in self.emotion_labels.keys():
            count = self.emotion_counts[emotion]
            percentage = (count / total) * 100 if total > 0 else 0
            
            # Update label
            self.emotion_labels[emotion].setText(f"{emotion}: {count} ({percentage:.1f}%)")
            
            # Update progress bar
            self.emotion_bars[emotion].setValue(int(percentage))
