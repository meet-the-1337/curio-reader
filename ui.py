import os
import sys
import webbrowser
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont, QPixmap, QKeySequence, QShortcut
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QScrollArea, QFrame, QProgressBar, QSizePolicy
)

from fetcher import StoryFetcher

CHANNELS = [
    ("wildlife", "🦁  Attenborough & Wildlife"),
    ("cosmos", "🚀  Sagan & Cosmos"),
    ("thinkers", "🧠  Feynman & Thinkers"),
    ("wisdom", "🏛️  Timeless Wisdom")
]

QSS_STYLE = """
QMainWindow {
    background-color: #0b0e14;
}

QWidget#CentralWidget {
    background-color: #0b0e14;
}

/* Header */
QFrame#HeaderFrame {
    background-color: rgba(18, 22, 31, 0.95);
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    padding: 6px 18px;
}

QLabel#AppTitle {
    color: #58a6ff;
    font-size: 16px;
    font-weight: 800;
    letter-spacing: 1.5px;
    font-family: 'Open Sans', sans-serif;
}

QLabel#AppSubtitle {
    color: #6e7681;
    font-size: 11px;
    font-family: 'JetBrains Mono', monospace;
}

/* Channel Tabs */
QPushButton.ChannelTab {
    background-color: transparent;
    color: #8b949e;
    font-size: 13px;
    font-weight: 600;
    padding: 7px 15px;
    border-radius: 8px;
    border: 1px solid transparent;
    font-family: 'Open Sans', sans-serif;
}

QPushButton.ChannelTab:hover {
    color: #e6edf3;
    background-color: rgba(255, 255, 255, 0.06);
}

QPushButton.ChannelTab[active="true"] {
    color: #ffffff;
    background-color: #1f6feb;
    border: 1px solid #388bfd;
}

/* Hero Image */
QLabel#HeroImage {
    background-color: #12161f;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.08);
}

/* Content Area */
QScrollArea {
    background-color: transparent;
    border: none;
}

QWidget#ScrollContent {
    background-color: transparent;
}

QLabel#CuratorBadge {
    color: #f0883e;
    font-size: 11.5px;
    font-weight: 800;
    letter-spacing: 1.2px;
    font-family: 'JetBrains Mono', monospace;
    background-color: rgba(240, 136, 62, 0.12);
    border: 1px solid rgba(240, 136, 62, 0.35);
    border-radius: 6px;
    padding: 4px 10px;
}

QLabel#StoryTitle {
    color: #f0f6fc;
    font-size: 26px;
    font-weight: 700;
    font-family: 'Open Sans', sans-serif;
    line-height: 1.25;
}

QLabel#StorySubtitle {
    color: #7d8590;
    font-size: 14.5px;
    font-family: 'Open Sans', sans-serif;
    margin-bottom: 6px;
}

QLabel#StoryBody {
    color: #d0d7de;
    font-size: 15px;
    line-height: 1.65;
    font-family: 'Open Sans', sans-serif;
}

/* Mental Model / Takeaway Card */
QFrame#TakeawayCard {
    background-color: rgba(56, 139, 253, 0.08);
    border: 1px solid rgba(56, 139, 253, 0.3);
    border-left: 4px solid #388bfd;
    border-radius: 8px;
    padding: 14px 18px;
    margin-top: 16px;
}

QLabel#TakeawayHeader {
    color: #58a6ff;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
    font-family: 'JetBrains Mono', monospace;
    margin-bottom: 4px;
}

QLabel#TakeawayBody {
    color: #e6edf3;
    font-size: 14px;
    line-height: 1.5;
    font-family: 'Open Sans', sans-serif;
}

/* Facts Card */
QFrame#FactsCard {
    background-color: rgba(22, 27, 34, 0.7);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 8px;
    padding: 12px 18px;
    margin-top: 10px;
}

QLabel#FactsHeader {
    color: #8b949e;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.8px;
    font-family: 'JetBrains Mono', monospace;
    margin-bottom: 4px;
}

QLabel#FactsBody {
    color: #c9d1d9;
    font-size: 13.5px;
    line-height: 1.5;
    font-family: 'Open Sans', sans-serif;
}

/* Bottom Bar */
QFrame#FooterFrame {
    background-color: rgba(18, 22, 31, 0.95);
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    padding: 8px 20px;
}

QPushButton.ActionButton {
    background-color: #21262d;
    color: #c9d1d9;
    font-size: 13px;
    font-weight: 600;
    padding: 8px 18px;
    border-radius: 8px;
    border: 1px solid rgba(240, 246, 252, 0.1);
    font-family: 'Open Sans', sans-serif;
}

QPushButton.ActionButton:hover {
    background-color: #30363d;
    color: #ffffff;
    border-color: #8b949e;
}

QPushButton.PrimaryActionButton {
    background-color: #238636;
    color: #ffffff;
    font-size: 13px;
    font-weight: bold;
    padding: 8px 22px;
    border-radius: 8px;
    border: 1px solid rgba(255, 255, 255, 0.15);
    font-family: 'Open Sans', sans-serif;
}

QPushButton.PrimaryActionButton:hover {
    background-color: #2ea043;
}

QLabel#KeyHint {
    color: #6e7681;
    font-size: 11px;
    font-family: 'JetBrains Mono', monospace;
}
"""

class FetchWorker(QThread):
    story_fetched = pyqtSignal(dict)

    def __init__(self, fetcher, channel):
        super().__init__()
        self.fetcher = fetcher
        self.channel = channel

    def run(self):
        lesson = self.fetcher.get_next_lesson(self.channel)
        if lesson:
            self.story_fetched.emit(lesson)

class CurioReaderWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Curio — Master Learning Reader")
        self.setObjectName("CurioWindow")
        self.resize(1060, 750)
        self.setMinimumSize(880, 600)

        self.fetcher = StoryFetcher()
        self.active_channel = "wildlife"
        self.current_story = None
        self.history = []
        self.history_idx = -1
        self.current_worker = None

        self.init_ui()
        self.init_shortcuts()
        self.setStyleSheet(QSS_STYLE)

        # Load first lesson
        self.load_channel("wildlife")

    def init_ui(self):
        central = QWidget(self)
        central.setObjectName("CentralWidget")
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 1. Header Frame
        header = QFrame()
        header.setObjectName("HeaderFrame")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(16, 8, 16, 8)
        header_layout.setSpacing(12)

        title_box = QVBoxLayout()
        title_box.setSpacing(1)
        title_lbl = QLabel("✨  CURIO")
        title_lbl.setObjectName("AppTitle")
        sub_lbl = QLabel("MASTER LEARNING READER")
        sub_lbl.setObjectName("AppSubtitle")
        title_box.addWidget(title_lbl)
        title_box.addWidget(sub_lbl)
        header_layout.addLayout(title_box)

        header_layout.addSpacing(18)

        # Channel Tabs
        self.tab_buttons = {}
        for ch_key, ch_label in CHANNELS:
            btn = QPushButton(ch_label)
            btn.setProperty("class", "ChannelTab")
            btn.setProperty("active", "false")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked, k=ch_key: self.switch_channel(k))
            header_layout.addWidget(btn)
            self.tab_buttons[ch_key] = btn

        header_layout.addStretch()

        # Close button in header
        close_btn = QPushButton("✕")
        close_btn.setProperty("class", "ChannelTab")
        close_btn.setToolTip("Close (Esc)")
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)

        main_layout.addWidget(header)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 0)
        self.progress_bar.setFixedHeight(2)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setStyleSheet("QProgressBar { background: transparent; border: none; } QProgressBar::chunk { background: #388bfd; }")
        self.progress_bar.hide()
        main_layout.addWidget(self.progress_bar)

        # 2. Scrollable Body
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        scroll_content = QWidget()
        scroll_content.setObjectName("ScrollContent")
        self.body_layout = QVBoxLayout(scroll_content)
        self.body_layout.setContentsMargins(42, 24, 42, 28)
        self.body_layout.setSpacing(14)

        # Hero image
        self.hero_label = QLabel()
        self.hero_label.setObjectName("HeroImage")
        self.hero_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.hero_label.setFixedHeight(290)
        self.hero_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.hero_label.setScaledContents(True)
        self.body_layout.addWidget(self.hero_label)

        # Curator Badge
        badge_layout = QHBoxLayout()
        self.curator_badge = QLabel("✨ FROM THE WORK OF GREAT THINKERS")
        self.curator_badge.setObjectName("CuratorBadge")
        badge_layout.addWidget(self.curator_badge)
        badge_layout.addStretch()
        self.body_layout.addLayout(badge_layout)

        # Headline
        self.title_label = QLabel("Loading master lesson...")
        self.title_label.setObjectName("StoryTitle")
        self.title_label.setWordWrap(True)
        self.body_layout.addWidget(self.title_label)

        # Subtitle
        self.subtitle_label = QLabel("")
        self.subtitle_label.setObjectName("StorySubtitle")
        self.subtitle_label.setWordWrap(True)
        self.body_layout.addWidget(self.subtitle_label)

        # Story text
        self.content_label = QLabel("")
        self.content_label.setObjectName("StoryBody")
        self.content_label.setWordWrap(True)
        self.content_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.body_layout.addWidget(self.content_label)

        # Mental Model / Takeaway Card
        self.takeaway_card = QFrame()
        self.takeaway_card.setObjectName("TakeawayCard")
        takeaway_layout = QVBoxLayout(self.takeaway_card)
        takeaway_layout.setContentsMargins(14, 12, 14, 12)
        takeaway_layout.setSpacing(6)

        takeaway_title = QLabel("💡  CORE MENTAL MODEL & TAKEAWAY")
        takeaway_title.setObjectName("TakeawayHeader")
        takeaway_layout.addWidget(takeaway_title)

        self.takeaway_body = QLabel("")
        self.takeaway_body.setObjectName("TakeawayBody")
        self.takeaway_body.setWordWrap(True)
        takeaway_layout.addWidget(self.takeaway_body)
        self.body_layout.addWidget(self.takeaway_card)

        # Facts Card
        self.facts_card = QFrame()
        self.facts_card.setObjectName("FactsCard")
        facts_layout = QVBoxLayout(self.facts_card)
        facts_layout.setContentsMargins(14, 10, 14, 10)
        facts_layout.setSpacing(6)

        facts_title = QLabel("KEY SCIENTIFIC & HISTORICAL EVIDENCE")
        facts_title.setObjectName("FactsHeader")
        facts_layout.addWidget(facts_title)

        self.facts_body = QLabel("")
        self.facts_body.setObjectName("FactsBody")
        self.facts_body.setWordWrap(True)
        facts_layout.addWidget(self.facts_body)
        self.body_layout.addWidget(self.facts_card)

        self.body_layout.addStretch()

        self.scroll.setWidget(scroll_content)
        main_layout.addWidget(self.scroll, 1)

        # 3. Footer Bar
        footer = QFrame()
        footer.setObjectName("FooterFrame")
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(20, 10, 20, 10)
        footer_layout.setSpacing(12)

        # Next / Shuffle Button
        self.next_btn = QPushButton("🔀  Next Master Lesson (Space)")
        self.next_btn.setProperty("class", "PrimaryActionButton")
        self.next_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.next_btn.clicked.connect(self.load_next_story)
        footer_layout.addWidget(self.next_btn)

        # Read more button
        self.read_more_btn = QPushButton("🔗  Original Source")
        self.read_more_btn.setProperty("class", "ActionButton")
        self.read_more_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.read_more_btn.clicked.connect(self.open_source_url)
        footer_layout.addWidget(self.read_more_btn)

        # Copy summary button
        copy_btn = QPushButton("📋  Copy Lesson")
        copy_btn.setProperty("class", "ActionButton")
        copy_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        copy_btn.clicked.connect(self.copy_text)
        footer_layout.addWidget(copy_btn)

        footer_layout.addStretch()

        key_hint = QLabel("Shortcuts: [Space] Next • [1-4] Channels • [Esc] Close")
        key_hint.setObjectName("KeyHint")
        footer_layout.addWidget(key_hint)

        main_layout.addWidget(footer)

    def init_shortcuts(self):
        # Space or Right Arrow for Next
        QShortcut(QKeySequence(Qt.Key.Key_Space), self, self.load_next_story)
        QShortcut(QKeySequence(Qt.Key.Key_Right), self, self.load_next_story)
        QShortcut(QKeySequence(Qt.Key.Key_R), self, self.load_next_story)

        # Left Arrow for Prev
        QShortcut(QKeySequence(Qt.Key.Key_Left), self, self.load_prev_story)

        # 1-4 for Channel tabs
        QShortcut(QKeySequence(Qt.Key.Key_1), self, lambda: self.switch_channel("wildlife"))
        QShortcut(QKeySequence(Qt.Key.Key_2), self, lambda: self.switch_channel("cosmos"))
        QShortcut(QKeySequence(Qt.Key.Key_3), self, lambda: self.switch_channel("thinkers"))
        QShortcut(QKeySequence(Qt.Key.Key_4), self, lambda: self.switch_channel("wisdom"))

        # Escape to Close
        QShortcut(QKeySequence(Qt.Key.Key_Escape), self, self.close)

    def switch_channel(self, channel_key):
        self.active_channel = channel_key
        for k, btn in self.tab_buttons.items():
            is_active = "true" if k == channel_key else "false"
            btn.setProperty("active", is_active)
            btn.style().unpolish(btn)
            btn.style().polish(btn)

        self.load_channel(channel_key)

    def load_channel(self, channel_key):
        self.progress_bar.show()
        self.next_btn.setEnabled(False)

        # Run fetch in background thread
        self.current_worker = FetchWorker(self.fetcher, channel_key)
        self.current_worker.story_fetched.connect(self.on_story_ready)
        self.current_worker.start()

    def load_next_story(self):
        self.load_channel(self.active_channel)

    def load_prev_story(self):
        if self.history_idx > 0:
            self.history_idx -= 1
            prev_story = self.history[self.history_idx]
            self.display_story(prev_story)

    def on_story_ready(self, story):
        self.progress_bar.hide()
        self.next_btn.setEnabled(True)
        self.history.append(story)
        self.history_idx = len(self.history) - 1
        self.display_story(story)

    def display_story(self, story):
        self.current_story = story
        self.title_label.setText(story.get("title", ""))
        self.subtitle_label.setText(story.get("subtitle", ""))
        
        badge_text = story.get("curator_badge", "✨ RECOMMENDED READ").upper()
        read_time = story.get("read_time", "3 MIN READ").upper()
        self.curator_badge.setText(f"{badge_text}  •  {read_time}")

        self.content_label.setText(story.get("content", ""))

        # Takeaway
        takeaway = story.get("key_takeaway", "")
        if takeaway:
            self.takeaway_card.show()
            self.takeaway_body.setText(takeaway)
        else:
            self.takeaway_card.hide()

        # Facts
        facts = story.get("facts", [])
        if facts:
            self.facts_card.show()
            bullet_text = "\n".join([f"•  {f}" for f in facts])
            self.facts_body.setText(bullet_text)
        else:
            self.facts_card.hide()

        # Image
        cached_img = story.get("cached_image")
        if cached_img and os.path.exists(cached_img):
            pixmap = QPixmap(cached_img)
            if not pixmap.isNull():
                scaled = pixmap.scaled(
                    1000, 300,
                    Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                    Qt.TransformationMode.SmoothTransformation
                )
                self.hero_label.setPixmap(scaled)
                self.hero_label.show()
            else:
                self.hero_label.hide()
        else:
            self.hero_label.hide()

        # Scroll to top
        self.scroll.verticalScrollBar().setValue(0)

    def open_source_url(self):
        if self.current_story and self.current_story.get("source_url"):
            webbrowser.open(self.current_story["source_url"])

    def copy_text(self):
        if self.current_story:
            title = self.current_story.get("title", "")
            badge = self.current_story.get("curator_badge", "")
            content = self.current_story.get("content", "")
            full = f"[{badge}]\n{title}\n\n{content}"
            QApplication.clipboard().setText(full)
