#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# ==============================================================
#   DIVINE INSPIRATION – ULTIMATE EDITION!
#   Real-Time News + LangChain Learning + Everything!
# ==============================================================

# CONFIGURATION - Modify these if needed:
OLLAMA_HOST = "localhost"          # Change if Ollama runs on different machine
OLLAMA_PORT = 11434                # Default Ollama port
OLLAMA_MODEL = "llama3.2:1b" # Default model - optimized for RTX 4050
# GPU SETUP: Ensure Ollama uses your RTX 4050
# Run: ollama serve --gpu-layers 999 (or set CUDA_VISIBLE_DEVICES=0)
# Llama 3.2 1B/3B models are perfect for RTX 4050 - fast & efficient

import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
import json
import os
from datetime import datetime
from PIL import Image, ImageTk
import threading
import requests
import time
import cv2
import re
import random
import urllib.parse

# --------------------------------------------------------------
#  LANGCHAIN for MEMORY & LEARNING!
# --------------------------------------------------------------
try:
    from langchain.memory import ConversationBufferMemory
    LANGCHAIN_AVAILABLE = True
    print("LangChain memory available - Divine will learn!")
except:
    LANGCHAIN_AVAILABLE = False
    print("LangChain not available: pip install langchain")

# --------------------------------------------------------------
#  OPTIONAL: AI VOICE
# --------------------------------------------------------------
try:
    import pyttsx3
    AI_VOICE_AVAILABLE = True
    print("AI voice available")
except:
    AI_VOICE_AVAILABLE = False
    print("AI voice not available: pip install pyttsx3")

# --------------------------------------------------------------
#  OPTIONAL: SPELL-CHECK
# --------------------------------------------------------------
try:
    from spellchecker import SpellChecker
    SPELL_CHECK_AVAILABLE = True
    print("Spell check available")
except:
    SPELL_CHECK_AVAILABLE = False

# --------------------------------------------------------------
#  OPTIONAL: VOICE-CLONING
# --------------------------------------------------------------
try:
    import torch
    import numpy as np
    from TTS.api import TTS
    from pydub import AudioSegment
    from pydub.playback import play
    import librosa
   
    # CRITICAL: Disable torchcodec before importing TTS to avoid Windows DLL errors
    import sys
    os.environ['TORCHAUDIO_USE_TORCHCODEC'] = '0'
    os.environ['USE_TORCHCODEC'] = '0'
   
    # Pre-emptively block torchcodec imports
    class MockTorchCodec:
        def __getattr__(self, name):
            raise ImportError("torchcodec disabled for Windows compatibility")
        def __call__(self, *args, **kwargs):
            raise ImportError("torchcodec disabled for Windows compatibility")
   
    sys.modules['torchcodec'] = MockTorchCodec()
    sys.modules['torchcodec._core'] = MockTorchCodec()
    sys.modules['torchcodec._core.ops'] = MockTorchCodec()
   
    # Patch torchaudio to use librosa for audio loading
    import torchaudio
    _original_load = torchaudio.load
   
    def _patched_load(filepath, *args, **kwargs):
        try:
            return _original_load(filepath, *args, **kwargs)
        except Exception as e:
            if 'torchcodec' in str(e).lower() or 'dll' in str(e).lower():
                print(f"Using librosa for audio loading (torchcodec bypass)")
                audio, sr = librosa.load(filepath, sr=22050, mono=True)
                audio_tensor = torch.from_numpy(audio).float().unsqueeze(0)
                return audio_tensor, 22050
            else:
                raise
   
    torchaudio.load = _patched_load
   
    # Patch torch.load for compatibility
    _orig_torch_load = torch.load
    def _patched_torch_load(*args, **kwargs):
        if "weights_only" not in kwargs:
            kwargs["weights_only"] = False
        return _orig_torch_load(*args, **kwargs)
    torch.load = _patched_torch_load
    VOICE_CLONING_AVAILABLE = True
    print("Voice cloning available")
except Exception as e:
    VOICE_CLONING_AVAILABLE = False
    print(f"Voice cloning not available: {e}")

# --------------------------------------------------------------
#  KING JAMES BIBLE INTEGRATION
# --------------------------------------------------------------
try:
    import bible
    BIBLE_AVAILABLE = True
    print("King James Bible available")
except:
    BIBLE_AVAILABLE = False
    print("Bible module not available: pip install bible")

# Fallback Bible verses if bible module not available
KJV_VERSES = {
    "John 3:16": "For God so loved the world, that he gave his only begotten Son, that whosoever believeth in him should not perish, but have everlasting life.",
    "Proverbs 3:5-6": "Trust in the LORD with all thine heart; and lean not unto thine own understanding. In all thy ways acknowledge him, and he shall direct thy paths.",
    "Philippians 4:13": "I can do all things through Christ which strengtheneth me.",
    "Joshua 1:9": "Have not I commanded thee? Be strong and of a good courage; be not afraid, neither be thou dismayed: for the LORD thy God is with thee whithersoever thou goest.",
    "Isaiah 41:10": "Fear thou not; for I am with thee: be not dismayed; for I am thy God: I will strengthen thee; yea, I will help thee; yea, I will uphold thee with the right hand of my righteousness.",
    "Romans 8:28": "And we know that all things work together for good to them that love God, to them who are the called according to his purpose.",
    "Matthew 5:16": "Let your light so shine before men, that they may see your good works, and glorify your Father which is in heaven."
}

# Complete chapters for reading
KJV_CHAPTERS = {
    "Matthew 2": [
        "1 Now when Jesus was born in Bethlehem of Judaea in the days of Herod the king, behold, there came wise men from the east to Jerusalem,",
        "2 Saying, Where is he that is born King of the Jews? for we have seen his star in the east, and are come to worship him.",
        "3 When Herod the king had heard these things, he was troubled, and all Jerusalem with him.",
        "4 And when he had gathered all the chief priests and scribes of the people together, he demanded of them where Christ should be born.",
        "5 And they said unto him, In Bethlehem of Judaea: for thus it is written by the prophet,",
        "6 And thou Bethlehem, in the land of Juda, art not the least among the princes of Juda: for out of thee shall come a Governor, that shall rule my people Israel.",
        "7 Then Herod, when he had privily called the wise men, enquired of them diligently what time the star appeared.",
        "8 And he sent them to Bethlehem, and said, Go and search diligently for the young child; and when ye have found him, bring me word again, that I may come and worship him also.",
        "9 When they had heard the king, they departed; and, lo, the star, which they saw in the east, went before them, till it came and stood over where the young child was.",
        "10 When they saw the star, they rejoiced with exceeding great joy.",
        "11 And when they were come into the house, they saw the young child with Mary his mother, and fell down, and worshipped him: and when they had opened their treasures, they presented unto him gifts; gold, and frankincense, and myrrh.",
        "12 And being warned of God in a dream that they should not return to Herod, they departed into their own country another way.",
        "13 And when they were departed, behold, the angel of the Lord appeareth to Joseph in a dream, saying, Arise, and take the young child and his mother, and flee into Egypt, and be thou there until I bring thee word: for Herod will seek the young child to destroy him.",
        "14 When he arose, he took the young child and his mother by night, and departed into Egypt:",
        "15 And was there until the death of Herod: that it might be fulfilled which was spoken of the Lord by the prophet, saying, Out of Egypt have I called my son.",
        "16 Then Herod, when he saw that he was mocked of the wise men, was exceeding wroth, and sent forth, and slew all the children that were in Bethlehem, and in all the coasts thereof, from two years old and under, according to the time which he had diligently enquired of the wise men.",
        "17 Then was fulfilled that which was spoken by Jeremy the prophet, saying,",
        "18 In Rama was there a voice heard, lamentation, and weeping, and great mourning, Rachel weeping for her children, and would not be comforted, because they are not.",
        "19 But when Herod was dead, behold, an angel of the Lord appeareth in a dream to Joseph in Egypt,",
        "20 Saying, Arise, and take the young child and his mother, and go into the land of Israel: for they are dead which sought the young child's life.",
        "21 And he arose, and took the young child and his mother, and came into the land of Israel.",
        "22 But when he heard that Archelaus did reign in Judaea in the room of his father Herod, he was afraid to go thither: notwithstanding, being warned of God in a dream, he turned aside into the parts of Galilee:",
        "23 And he came and dwelt in a city called Nazareth: that it might be fulfilled which was spoken by the prophets, He shall be called a Nazarene."
    ],
    "Psalm 23": [
        "1 The LORD is my shepherd; I shall not want.",
        "2 He maketh me to lie down in green pastures: he leadeth me beside the still waters.",
        "3 He restoreth my soul: he leadeth me in the paths of righteousness for his name's sake.",
        "4 Yea, though I walk through the valley of the shadow of death, I will fear no evil: for thou art with me; thy rod and thy staff they comfort me.",
        "5 Thou preparest a table before me in the presence of mine enemies: thou anointest my head with oil; my cup runneth over.",
        "6 Surely goodness and mercy shall follow me all the days of my life: and I will dwell in the house of the LORD for ever."
    ],
    "1 Corinthians 13": [
        "1 Though I speak with the tongues of men and of angels, and have not charity, I am become as sounding brass, or a tinkling cymbal.",
        "2 And though I have the gift of prophecy, and understand all mysteries, and all knowledge; and though I have all faith, so that I could remove mountains, and have not charity, I am nothing.",
        "3 And though I bestow all my goods to feed the poor, and though I give my body to be burned, and have not charity, it profiteth me nothing.",
        "4 Charity suffereth long, and is kind; charity envieth not; charity vaunteth not itself, is not puffed up,",
        "5 Doth not behave itself unseemly, seeketh not her own, is not easily provoked, thinketh no evil;",
        "6 Rejoiceth not in iniquity, but rejoiceth in the truth;",
        "7 Beareth all things, believeth all things, hopeth all things, endureth all things.",
        "8 Charity never faileth: but whether there be prophecies, they shall fail; whether there be tongues, they shall cease; whether there be knowledge, it shall vanish away.",
        "9 For we know in part, and we prophesy in part.",
        "10 But when that which is perfect is come, then that which is in part shall be done away.",
        "11 When I was a child, I spake as a child, I understood as a child, I thought as a child: but when I became a man, I put away childish things.",
        "12 For now we see through a glass, darkly; but then face to face: now I know in part; but then shall I know even as also I am known.",
        "13 And now abideth faith, hope, charity, these three; but the greatest of these is charity."
    ]
}

class BibleReader:
    def __init__(self):
        self.bible_api = None
        if BIBLE_AVAILABLE:
            try:
                self.bible_api = bible.Bible()
                print("Bible API initialized")
            except Exception as e:
                print(f"Bible API init failed: {e}")
        else:
            print("Using built-in KJV verses")
   
    def get_chapter(self, chapter_reference):
        if self.bible_api:
            try:
                # Try to get chapter from bible API
                chapter = self.bible_api.get_chapter(chapter_reference)
                if chapter:
                    return chapter
            except:
                pass
       
        # Fallback to built-in chapters
        return KJV_CHAPTERS.get(chapter_reference, None)
   
    def get_verse(self, reference):
        if self.bible_api:
            try:
                verse = self.bible_api.get(reference)
                return verse if verse else None
            except:
                pass
       
        # Fallback to built-in verses
        return KJV_VERSES.get(reference, None)
   
    def search_verses(self, keyword):
        results = []
       
        if self.bible_api:
            try:
                # Search with bible API if available
                verses = self.bible_api.search(keyword)
                for v in verses[:5]:
                    results.append(f"{v.reference}: {v.text}")
            except:
                pass
       
        # Fallback search in built-in verses
        if not results:
            for ref, text in KJV_VERSES.items():
                if keyword.lower() in text.lower() or keyword.lower() in ref.lower():
                    results.append(f"{ref}: {text}")
       
        return results

# Initialize Bible reader
bible_reader = BibleReader() if BIBLE_AVAILABLE or KJV_VERSES else None

# --------------------------------------------------------------
#  BOOK WRITING SYSTEM
# --------------------------------------------------------------
class BookWriter:
    def __init__(self):
        self.books = {}
        self.current_book = None
        self.current_chapter = 1
        self.book_templates = {
            "Christian Fiction": {
                "structure": "Introduction, Rising Action, Climax, Falling Action, Resolution",
                "themes": "Faith, Redemption, Grace, Love, Forgiveness",
                "elements": "Character development, Spiritual journey, Biblical principles"
            },
            "Bible Study": {
                "structure": "Introduction, Historical Context, Verse Analysis, Application, Conclusion",
                "themes": "Scripture, Theology, Practical application, Prayer",
                "elements": "Exegesis, Cross-references, Modern relevance"
            },
            "Christian Living": {
                "structure": "Problem, Biblical Foundation, Practical Steps, Examples, Conclusion",
                "themes": "Daily faith, Spiritual growth, Life challenges, Victory in Christ",
                "elements": "Personal stories, Biblical references, Action steps"
            },
            "Theology": {
                "structure": "Introduction, Biblical Basis, Historical Development, Modern Application, Conclusion",
                "themes": "Doctrine, Church history, Contemporary issues, Spiritual formation",
                "elements": "Scholarly research, Scripture analysis, Practical implications"
            }
        }
   
    def create_book(self, title, book_type, description=""):
        book_id = f"book_{len(self.books) + 1}"
        template = self.book_templates.get(book_type, self.book_templates["Christian Fiction"])
       
        self.books[book_id] = {
            "id": book_id,
            "title": title,
            "type": book_type,
            "description": description,
            "template": template,
            "outline": [],
            "chapters": {},
            "current_chapter": 1,
            "total_chapters": 12,
            "word_count": 0,
            "created": datetime.now().isoformat(),
            "last_modified": datetime.now().isoformat()
        }
       
        self.current_book = book_id
        return book_id
   
    def generate_outline(self, book_id, theme=""):
        if book_id not in self.books:
            return None
       
        book = self.books[book_id]
        template = book["template"]
       
        # Generate chapter outline based on book type
        outline = []
        if book["type"] == "Christian Fiction":
            outline = [
                "Chapter 1: The Call - Introduction to main character and their spiritual state",
                "Chapter 2: The Crisis - Major life challenge that tests faith",
                "Chapter 3: The Search - Character begins seeking divine guidance",
                "Chapter 4: The Discovery - Finding Scripture or spiritual mentor",
                "Chapter 5: The Struggle - Internal conflict and growth",
                "Chapter 6: The Breakthrough - Moment of spiritual revelation",
                "Chapter 7: The Test - Applying faith in practical situation",
                "Chapter 8: The Victory - Overcoming through faith",
                "Chapter 9: The Ministry - Helping others with gained wisdom",
                "Chapter 10: The Reflection - Looking back at spiritual journey",
                "Chapter 11: The Future - New challenges with strengthened faith",
                "Chapter 12: The Legacy - Impact on others and spiritual maturity"
            ]
        elif book["type"] == "Bible Study":
            outline = [
                "Chapter 1: Introduction to the Biblical Topic",
                "Chapter 2: Historical and Cultural Context",
                "Chapter 3: Key Scripture Passages and Analysis",
                "Chapter 4: Theological Foundations",
                "Chapter 5: Cross-References and Biblical Harmony",
                "Chapter 6: Practical Applications for Daily Life",
                "Chapter 7: Common Misinterpretations Clarified",
                "Chapter 8: Examples from Biblical Characters",
                "Chapter 9: Prayer and Meditation Guide",
                "Chapter 10: Sharing with Others",
                "Chapter 11: Deepening Understanding",
                "Chapter 12: Conclusion and Next Steps"
            ]
        elif book["type"] == "Christian Living":
            outline = [
                "Chapter 1: Understanding the Challenge",
                "Chapter 2: What the Bible Says",
                "Chapter 3: Biblical Examples and Role Models",
                "Chapter 4: Practical Steps for Change",
                "Chapter 5: Overcoming Obstacles",
                "Chapter 6: Building Spiritual Habits",
                "Chapter 7: Finding Support in Community",
                "Chapter 8: Prayer and Spiritual Disciplines",
                "Chapter 9: Measuring Spiritual Growth",
                "Chapter 10: Helping Others Through Similar Struggles",
                "Chapter 11: Maintaining Long-term Victory",
                "Chapter 12: Testimony and Giving Glory to God"
            ]
        else:  # Theology
            outline = [
                "Chapter 1: Introduction to the Doctrine",
                "Chapter 2: Biblical Foundations",
                "Chapter 3: Historical Development",
                "Chapter 4: Key Theologians and Their Contributions",
                "Chapter 5: Contemporary Relevance",
                "Chapter 6: Common Misconceptions",
                "Chapter 7: Practical Implications for Believers",
                "Chapter 8: Relation to Other Doctrines",
                "Chapter 9: Pastoral Applications",
                "Chapter 10: Academic Perspectives",
                "Chapter 11: Future Directions",
                "Chapter 12: Conclusion and Integration"
            ]
       
        self.books[book_id]["outline"] = outline
        return outline
   
    def write_chapter(self, book_id, chapter_num, content):
        if book_id not in self.books:
            return False
       
        book = self.books[book_id]
        book["chapters"][chapter_num] = {
            "content": content,
            "word_count": len(content.split()),
            "written": datetime.now().isoformat()
        }
       
        # Update book word count
        total_words = sum(ch["word_count"] for ch in book["chapters"].values())
        book["word_count"] = total_words
        book["last_modified"] = datetime.now().isoformat()
       
        return True
   
    def get_book_progress(self, book_id):
        if book_id not in self.books:
            return None
       
        book = self.books[book_id]
        completed_chapters = len(book["chapters"])
        total_chapters = book["total_chapters"]
        progress = (completed_chapters / total_chapters) * 100
       
        return {
            "completed_chapters": completed_chapters,
            "total_chapters": total_chapters,
            "progress_percentage": progress,
            "word_count": book["word_count"],
            "estimated_total_words": book["word_count"] / (completed_chapters / total_chapters) if completed_chapters > 0 else 0
        }
   
    def export_book(self, book_id, format_type="markdown"):
        if book_id not in self.books:
            return None
       
        book = self.books[book_id]
        content = []
       
        if format_type == "markdown":
            content.append(f"# {book['title']}\n")
            content.append(f"**Type:** {book['type']}\n")
            content.append(f"**Description:** {book['description']}\n\n")
            content.append("## Outline\n")
            for i, outline_item in enumerate(book["outline"], 1):
                content.append(f"{i}. {outline_item}\n")
            content.append("\n## Chapters\n")
           
            for chapter_num in sorted(book["chapters"].keys()):
                chapter = book["chapters"][chapter_num]
                content.append(f"\n### Chapter {chapter_num}\n")
                content.append(f"{chapter['content']}\n")
       
        return "\n".join(content)

# Initialize Book Writer
book_writer = BookWriter()
# --------------------------------------------------------------
#  SMART WEB SEARCH DETECTION
# --------------------------------------------------------------
def is_web_search_query(message: str) -> tuple[bool, str]:
    """
    Detect if user is asking for current information that needs web search
    Returns (should_search, search_query)
    """
    message_lower = message.lower()
   
    # Keywords that indicate need for current web information
    news_keywords = [
        'news', 'latest', 'recent', 'current', 'today', 'yesterday',
        'breaking', 'update', 'happening', 'going on', 'up to',
        'what\'s new', 'what\'s happening', 'recently', 'this week',
        'headlines', 'reports', 'announced', 'released'
    ]
   
    # Keywords for specific topics that usually need current info
    topic_keywords = [
        'president', 'biden', 'trump', 'white house', 'congress', 'senate',
        'stock market', 'economy', 'inflation', 'fed', 'interest rates',
        'weather', 'hurricane', 'storm', 'earthquake', 'flood',
        'covid', 'pandemic', 'health', 'vaccine', 'disease',
        'war', 'ukraine', 'russia', 'israel', 'gaza', 'conflict',
        'election', 'vote', 'poll', 'campaign', 'primary',
        'sports', 'nfl', 'nba', 'mlb', 'world cup', 'olympics',
        'technology', 'apple', 'google', 'microsoft', 'tesla',
        'crypto', 'bitcoin', 'ethereum', 'market', 'price'
    ]
   
    # Check for news/time keywords
    has_news_keyword = any(keyword in message_lower for keyword in news_keywords)
   
    # Check for topic keywords
    has_topic_keyword = any(keyword in message_lower for keyword in topic_keywords)
   
    # Check for questions about current events
    current_event_patterns = [
        r'what.*been.*up',
        r'what.*happening',
        r'what.*going on',
        r'what.*new',
        r'what.*latest',
        r'what.*current',
        r'what.*recent',
        r'how.*doing',
        r'any.*news',
        r'what.*think.*about',
        r'what.*say.*about'
    ]
   
    has_current_pattern = any(re.search(pattern, message_lower) for pattern in current_event_patterns)
   
    # Determine if web search is needed
    should_search = has_news_keyword or has_topic_keyword or has_current_pattern
   
    # Extract search query (remove question words and focus on key terms)
    if should_search:
        # Remove common question words
        query = message_lower
        question_words = ['what', 'how', 'when', 'where', 'why', 'who', 'been', 'up to', 'going on', 'happening']
        for word in question_words:
            query = query.replace(word, '')
       
        # Clean up and extract key terms
        query = re.sub(r'[^\w\s]', ' ', query)
        words = query.split()
       
        # Keep important words (filter out small words)
        important_words = [word for word in words if len(word) > 2]
       
        if important_words:
            search_query = ' '.join(important_words[:5])  # Limit to 5 words
            return True, search_query
   
    return False, ""

# --------------------------------------------------------------
#  ENHANCED WEB SEARCH - GOOGLE NEWS + WIKIPEDIA + BING!
# --------------------------------------------------------------
def web_search(query: str, max_results: int = 5) -> str:
    """
    Enhanced multi-source web search:
    1. Fox News (for breaking news)
    2. Google News (for current events)
    3. CNN (for politics/breaking news)
    4. Reuters (for factual reporting)
    5. Wikipedia (for background)
    6. Bing (fallback)
    """
   
    results = []
    sources = []
   
    # Method 1: Fox News (Breaking News)
    try:
        print(f"🦊 Searching Fox News for: {query}")
        
        safe_query = urllib.parse.quote_plus(query)
        fox_url = f"https://www.foxnews.com/search?q={safe_query}"
        
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }
        
        response = requests.get(fox_url, headers=headers, timeout=15)
        
        if response.status_code == 200:
            text = response.text
            article_pattern = r'<h2[^>]*>(.*?)</h2>.*?<div[^>]*>(.*?)</div>'
            matches = re.findall(article_pattern, text, re.DOTALL)
            
            for title, snippet in matches[:3]:
                clean_title = re.sub(r'<[^>]+>', '', title).strip()
                clean_snippet = re.sub(r'<[^>]+>', '', snippet).strip()
                
                if clean_title and len(clean_title) > 10:
                    result_text = f"🦊 **{clean_title}**\n{clean_snippet if clean_snippet else ''}"
                    if result_text not in results:
                        results.append(result_text)
                        sources.append("Fox News")
            
            if results:
                print(f"✅ Fox News found {len(results)} articles")
    
    except Exception as e:
        print(f"⚠️ Fox News failed: {e}")
   
    # Method 2: Google News (Current Events)
    try:
        print(f"📰 Searching Google News for: {query}")
       
        safe_query = urllib.parse.quote_plus(query)
        news_url = f"https://news.google.com/search?q={safe_query}&hl=en-US&gl=US&ceid=US:en"
       
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }
       
        response = requests.get(news_url, headers=headers, timeout=15)
       
        if response.status_code == 200:
            text = response.text
            article_pattern = r'<h3[^>]*>(.*?)</h3>.*?<div[^>]*>(.*?)</div>'
            matches = re.findall(article_pattern, text, re.DOTALL)
           
            for title, snippet in matches[:3]:
                clean_title = re.sub(r'<[^>]+>', '', title).strip()
                clean_snippet = re.sub(r'<[^>]+>', '', snippet).strip()
               
                if clean_title and len(clean_title) > 10:
                    result_text = f"📰 **{clean_title}**\n{clean_snippet if clean_snippet else ''}"
                    if result_text not in results:
                        results.append(result_text)
                        sources.append("Google News")
           
            if results:
                print(f"✅ Google News found {len(results)} articles")
   
    except Exception as e:
        print(f"⚠️ Google News failed: {e}")
   
    # Method 2: Wikipedia
    try:
        print(f"📚 Searching Wikipedia for: {query}")
       
        wiki_search_url = "https://en.wikipedia.org/w/api.php"
        params = {
            "action": "opensearch",
            "search": query,
            "limit": 2,
            "format": "json"
        }
       
        response = requests.get(wiki_search_url, params=params, timeout=10)
       
        if response.status_code == 200:
            data = response.json()
            titles = data[1] if len(data) > 1 else []
           
            for title in titles[:1]:
                content_params = {
                    "action": "query",
                    "prop": "extracts",
                    "exintro": True,
                    "explaintext": True,
                    "titles": title,
                    "format": "json"
                }
               
                content_resp = requests.get(wiki_search_url, params=content_params, timeout=10)
               
                if content_resp.status_code == 200:
                    content_data = content_resp.json()
                    pages = content_data.get("query", {}).get("pages", {})
                   
                    for page_id, page_data in pages.items():
                        extract = page_data.get("extract", "")
                        if extract:
                            paragraphs = extract.split("\n")[:2]
                            wiki_text = "\n".join(paragraphs)
                            if wiki_text not in results:
                                results.append(f"📚 **Wikipedia: {title}**\n{wiki_text}")
                                sources.append("Wikipedia")
           
            if len(results) > len(sources) - 1:
                print(f"✅ Wikipedia found background info")
   
    except Exception as e:
        print(f"⚠️ Wikipedia search failed: {e}")
   
    # Method 3: Bing Search
    if len(results) < 3:
        try:
            print(f"🔍 Trying Bing search...")
           
            safe_query = urllib.parse.quote_plus(query)
            search_url = f"https://www.bing.com/search?q={safe_query}"
           
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            }
           
            response = requests.get(search_url, headers=headers, timeout=15)
           
            if response.status_code == 200:
                text = response.text
                snippets = re.findall(r'<p[^>]*>(.*?)</p>', text, re.DOTALL)
               
                for snippet in snippets:
                    clean = re.sub(r'<[^>]+>', '', snippet).strip()
                   
                    if 50 < len(clean) < 400 and not any(skip in clean.lower() for skip in ['cookie', 'privacy', 'sign in']):
                        if clean not in results:
                            results.append(f"🔍 {clean}")
                            sources.append("Bing")
                       
                        if len(results) >= max_results:
                            break
               
                if len(results) > len(sources) - len([s for s in sources if s == "Bing"]):
                    print(f"✅ Bing found additional results")
       
        except Exception as e:
            print(f"⚠️ Bing search failed: {e}")
   
    # Format results with timestamp
    if results:
        timestamp = datetime.now().strftime("%B %d, %Y at %I:%M %p")
        formatted = f"\n\n{'='*60}\n🌐 WEB SEARCH RESULTS for: {query}\n{'='*60}\n\n"
        formatted += "\n\n---\n\n".join(results[:max_results])
        formatted += f"\n\n{'='*60}\n📅 Sources: {', '.join(set(sources))}\n🕐 Retrieved: {timestamp}\n{'='*60}\n"
        print(f"✅ Total: {len(results)} results from {len(set(sources))} sources")
        return formatted
   
    print("❌ No results found")
    return "SEARCH_FAILED: No results found."

# --------------------------------------------------------------
#  IMAGE SEARCH - Unsplash → Bing → Lorem Picsum
# --------------------------------------------------------------
try:
    def _is_placeholder_image(data: bytes) -> bool:
        return len(data) < 10_000

    def _download(url: str):
        try:
            r = requests.get(url, timeout=12, allow_redirects=True)
            return r.content if r.status_code == 200 else None
        except:
            return None

    def _unsplash(query: str, w: int = 400, h: int = 350):
        safe = urllib.parse.quote_plus(query)
        base = f"https://source.unsplash.com/{w}x{h}/?{safe}"
        headers = {"User-Agent": "DivineInspiration/1.0"}

        for attempt in range(1, 4):
            try:
                head = requests.head(base, timeout=12, allow_redirects=False, headers=headers)
                if head.status_code not in (301, 302):
                    raise RuntimeError(f"HEAD returned {head.status_code}")
                img_url = head.headers.get("Location")
                if not img_url:
                    raise RuntimeError("No Location header")
                img_data = _download(img_url)
                if not img_data or _is_placeholder_image(img_data):
                    raise RuntimeError("Placeholder image")
                cache_dir = os.path.join(os.path.abspath(os.path.dirname(__file__)), "image_cache")
                os.makedirs(cache_dir, exist_ok=True)
                fname = f"{safe[:30]}_{random.randint(0,9999)}.jpg"
                out_path = os.path.join(cache_dir, fname)
                with open(out_path, "wb") as f:
                    f.write(img_data)
                print(f"✅ Unsplash found image")
                return out_path
            except Exception as e:
                print(f"⚠️ Unsplash attempt {attempt} failed: {e}")
                if attempt < 3:
                    time.sleep(0.8 * attempt)
        return None

    def _bing_images(query: str, w: int = 400, h: int = 350):
        try:
            safe = urllib.parse.quote_plus(query)
            search_url = f"https://www.bing.com/images/search?q={safe}&FORM=HDRSC2"
            headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
           
            response = requests.get(search_url, headers=headers, timeout=12)
            if response.status_code != 200:
                raise RuntimeError(f"Bing returned {response.status_code}")
           
            pattern = r'"murl":"(https?://[^"]+)"'
            matches = re.findall(pattern, response.text)
           
            if not matches:
                raise RuntimeError("No images found")
           
            for img_url in matches[:5]:
                try:
                    img_url = img_url.replace('\\u002f', '/')
                    img_data = _download(img_url)
                    if not img_data or len(img_data) < 5000:
                        continue
                   
                    cache_dir = os.path.join(os.path.abspath(os.path.dirname(__file__)), "image_cache")
                    os.makedirs(cache_dir, exist_ok=True)
                    fname = f"{safe[:30]}_bing_{random.randint(0,9999)}.jpg"
                    out_path = os.path.join(cache_dir, fname)
                   
                    with open(out_path, "wb") as f:
                        f.write(img_data)
                   
                    print(f"✅ Bing found image")
                    return out_path
                except:
                    continue
           
            raise RuntimeError("All downloads failed")
        except Exception as e:
            print(f"⚠️ Bing search failed: {e}")
            return None

    def _lorem_picsum(query: str, w: int = 400, h: int = 350):
        try:
            seed = abs(hash(query)) % 1000
            img_url = f"https://picsum.photos/seed/{seed}/{w}/{h}"
            img_data = _download(img_url)
            if not img_data:
                raise RuntimeError("Download failed")
           
            cache_dir = os.path.join(os.path.abspath(os.path.dirname(__file__)), "image_cache")
            os.makedirs(cache_dir, exist_ok=True)
            safe = urllib.parse.quote_plus(query)
            fname = f"{safe[:30]}_picsum_{random.randint(0,9999)}.jpg"
            out_path = os.path.join(cache_dir, fname)
           
            with open(out_path, "wb") as f:
                f.write(img_data)
           
            print(f"✅ Lorem Picsum fallback image")
            return out_path
        except Exception as e:
            print(f"⚠️ Lorem Picsum failed: {e}")
            return None

    def search_image(query: str, width: int = 400, height: int = 350):
        clean = re.sub(r"[^\w\s-]", "", query).strip()
        if not clean:
            return None
        print(f"🔎 Searching image for: {clean}")

        for func in (_unsplash, _bing_images, _lorem_picsum):
            path = func(clean, width, height)
            if path:
                return path
        return None

    IMAGE_SEARCH_AVAILABLE = True
    print("✅ Image search available")
except:
    IMAGE_SEARCH_AVAILABLE = False

# --------------------------------------------------------------
#  LANGCHAIN MEMORY - Divine learns!
# --------------------------------------------------------------
class DivineMemory:
    def __init__(self):
        self.memory_file = "divine_memory.pkl"
        self.knowledge_base = {}
        self.conversation_count = 0
        self.learned_facts = []
       
        if LANGCHAIN_AVAILABLE:
            self.memory = ConversationBufferMemory()
            self.load_memory()
        else:
            self.memory = None
   
    def load_memory(self):
        try:
            if os.path.exists(self.memory_file):
                with open(self.memory_file, 'rb') as f:
                    data = pickle.load(f)
                    self.knowledge_base = data.get('knowledge', {})
                    self.conversation_count = data.get('count', 0)
                    self.learned_facts = data.get('facts', [])
                print(f"✅ Loaded {len(self.knowledge_base)} memories, {self.conversation_count} conversations")
        except Exception as e:
            print(f"⚠️ Could not load memory: {e}")
   
    def save_memory(self):
        try:
            data = {
                'knowledge': self.knowledge_base,
                'count': self.conversation_count,
                'facts': self.learned_facts
            }
            with open(self.memory_file, 'wb') as f:
                pickle.dump(data, f)
            print(f"✅ Saved {len(self.knowledge_base)} memories")
        except Exception as e:
            print(f"⚠️ Could not save memory: {e}")
   
    def learn_fact(self, topic: str, fact: str):
        if topic not in self.knowledge_base:
            self.knowledge_base[topic] = []
        self.knowledge_base[topic].append({
            'fact': fact,
            'learned': datetime.now().isoformat()
        })
        self.learned_facts.append(f"{topic}: {fact}")
        print(f"🧠 Learned: {topic} - {fact}")
   
    def recall(self, topic: str) -> str:
        if topic in self.knowledge_base:
            facts = self.knowledge_base[topic]
            return f"I remember {len(facts)} thing(s) about {topic}:\n" + "\n".join([f"- {f['fact']}" for f in facts])
        return f"I don't have any memories about {topic} yet."
   
    def get_context(self) -> str:
        context = f"\n\n🧠 MY MEMORY ({self.conversation_count} conversations):\n"
        if self.learned_facts:
            recent = self.learned_facts[-10:]
            context += "Recent things I've learned:\n" + "\n".join([f"- {f}" for f in recent])
        else:
            context += "No learned facts yet."
        return context

# --------------------------------------------------------------
#  AI VOICE
# --------------------------------------------------------------
class AIVoice:
    def __init__(self):
        self.engine = None
        self.is_speaking = False
        self.speak_thread = None
        self.voice_initialized = False
       
        if AI_VOICE_AVAILABLE:
            self._initialize_engine()
   
    def _initialize_engine(self):
        """Initialize or reinitialize the pyttsx3 engine"""
        try:
            # Clean up any existing engine
            if self.engine:
                try:
                    self.engine.stop()
                except:
                    pass
                self.engine = None
           
            # Create fresh engine instance
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 150)
            self.engine.setProperty('volume', 0.9)
           
            # Find best voice
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if 'male' in voice.name.lower() and 'david' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
                elif 'male' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
           
            self.voice_initialized = True
            print("✅ AI voice initialized successfully")
            return True
        except Exception as e:
            print(f"❌ AI voice init failed: {e}")
            self.engine = None
            self.voice_initialized = False
            return False
   
    def speak(self, text):
        if not AI_VOICE_AVAILABLE:
            print("❌ AI Voice not available")
            return False
       
        # Clean the text
        if not text or not text.strip():
            print("❌ No text to speak")
            return False
       
        clean_text = text.strip()
        # Remove problematic characters that can cause pyttsx3 to crash
        clean_text = re.sub(r'[""''`]', '', clean_text)
        clean_text = re.sub(r'\s+', ' ', clean_text)
       
        print(f"🔊 AI Voice attempting to speak: {clean_text[:50]}...")
       
        if self.is_speaking:
            print("⚠️ AI voice already speaking, stopping...")
            self.stop()
            time.sleep(0.2)
       
        def worker():
            try:
                self.is_speaking = True
                print(f"🔊 AI Voice speaking: {clean_text[:50]}...")
               
                # ALWAYS try to reinitialize for maximum reliability
                if not self._initialize_engine():
                    print("❌ Could not initialize AI voice engine")
                    return
               
                # Double check we have an engine
                if not self.engine:
                    print("❌ Engine is None after initialization")
                    return
               
                try:
                    # Stop any current speech
                    self.engine.stop()
                except Exception as stop_error:
                    print(f"⚠️ Error stopping engine: {stop_error}")
               
                try:
                    # Speak the text
                    self.engine.say(clean_text)
                    print("🔊 Engine.say() called, running runAndWait()...")
                    self.engine.runAndWait()
                    print("✅ AI Voice finished speaking successfully")
                   
                except Exception as speak_error:
                    print(f"❌ Engine speech error: {speak_error}")
                    # Try to reinitialize for next time
                    self.voice_initialized = False
                    self.engine = None
               
            except Exception as e:
                print(f"❌ AI Voice speech error: {e}")
                # Try to reinitialize for next time
                self.voice_initialized = False
                self.engine = None
            finally:
                self.is_speaking = False
                print("🔊 AI Voice worker completed")
       
        self.speak_thread = threading.Thread(target=worker, daemon=True)
        self.speak_thread.start()
        return True
   
    def test_voice(self):
        """Test function to debug AI voice issues"""
        print("🔊 Testing AI voice...")
       
        if not AI_VOICE_AVAILABLE:
            print("❌ AI Voice not available")
            return False
       
        try:
            # Try to initialize
            if self._initialize_engine():
                print("✅ Engine initialized successfully")
               
                # Try to speak a simple test message
                test_text = "AI voice test working"
                print(f"🔊 Testing with: {test_text}")
               
                self.engine.say(test_text)
                self.engine.runAndWait()
               
                print("✅ AI voice test completed successfully")
                return True
            else:
                print("❌ Failed to initialize engine for test")
                return False
               
        except Exception as e:
            print(f"❌ AI voice test failed: {e}")
            return False
   
    def stop(self):
        if self.engine:
            try:
                self.engine.stop()
            except:
                pass
        self.is_speaking = False
        if self.speak_thread and self.speak_thread.is_alive():
            self.speak_thread.join(timeout=0.5)

# --------------------------------------------------------------
#  SPELL CHECK
# --------------------------------------------------------------
class TextSpellChecker:
    def __init__(self):
        self.spell = SpellChecker() if SPELL_CHECK_AVAILABLE else None

    def check_text(self, text):
        if not self.spell:
            return None, "Spell checker not available"
        try:
            words = text.split()
            misspelled = self.spell.unknown(words)
            if not misspelled:
                return None, "✅ No spelling errors found!"
            corrections = {}
            for w in misspelled:
                c = self.spell.correction(w)
                if c and c != w:
                    corrections[w] = c
            return corrections, f"Found {len(corrections)} spelling errors"
        except Exception as e:
            return None, f"Spell check failed: {e}"

    def auto_correct_text(self, text):
        if not self.spell:
            return text, "Spell checker not available"
        try:
            words = text.split()
            corrected = []
            changes = 0
            for w in words:
                if w.lower() in self.spell.unknown([w.lower()]):
                    c = self.spell.correction(w.lower())
                    if c and c != w.lower():
                        if w[0].isupper():
                            c = c.capitalize()
                        corrected.append(c)
                        changes += 1
                    else:
                        corrected.append(w)
                else:
                    corrected.append(w)
            return " ".join(corrected), f"✅ Corrected {changes} spelling errors"
        except Exception as e:
            return text, f"Auto correction failed: {e}"

# --------------------------------------------------------------
#  VOICE CLONING
# --------------------------------------------------------------
class VoiceCloner:
    def __init__(self):
        self.tts = None
        self.voice_sample = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.temp_audio_dir = "voice_recordings"
        os.makedirs(self.temp_audio_dir, exist_ok=True)
        self.model_loaded = False
        self.recording_counter = 1

    def set_voice_sample(self, path):
        if not os.path.exists(path):
            return False, "Voice sample file not found"
        try:
            import shutil
            ffmpeg_path = shutil.which("ffmpeg")
            if ffmpeg_path:
                AudioSegment.converter = ffmpeg_path
                print(f"ffmpeg found: {ffmpeg_path}")
            
            # Convert voice sample to WAV format to avoid torchcodec issues
            if not path.lower().endswith('.wav'):
                print(f" Converting {os.path.basename(path)} to WAV...")
                audio = AudioSegment.from_file(path)
               
                # Ensure audio is at least 3 seconds for good speaker embedding
                if len(audio) < 3000:
                    print(f"⚠️ Voice sample is short ({len(audio)/1000:.1f}s), looping to 3 seconds...")
                    while len(audio) < 3000:
                        audio = audio + audio
                    audio = audio[:3000]
               
                wav_path = os.path.join(
                    self.temp_audio_dir,
                    "voice_sample_" + os.path.splitext(os.path.basename(path))[0] + ".wav"
                )
                audio.export(wav_path, format="wav")
                self.voice_sample = wav_path
                print(f"✓ Voice sample converted and set: {wav_path} ({len(audio)/1000:.1f}s)")
            else:
                # Even if it's WAV, validate it's at least 3 seconds
                audio = AudioSegment.from_wav(path)
                if len(audio) < 3000:
                    print(f"⚠️ Voice sample is short ({len(audio)/1000:.1f}s), looping to 3 seconds...")
                    while len(audio) < 3000:
                        audio = audio + audio
                    audio = audio[:3000]
                   
                    wav_path = os.path.join(
                        self.temp_audio_dir,
                        "voice_sample_" + os.path.splitext(os.path.basename(path))[0] + ".wav"
                    )
                    audio.export(wav_path, format="wav")
                    self.voice_sample = wav_path
                    print(f"✓ Voice sample extended and set: {wav_path} ({len(audio)/1000:.1f}s)")
                else:
                    self.voice_sample = path
                    print(f"✓ Voice sample set: {path} ({len(audio)/1000:.1f}s)")
           
            return True, f"Voice loaded: {os.path.basename(path)}"
        except Exception as e:
            return False, f"Failed to process voice sample: {e}"

    def load_model(self):
        if self.model_loaded:
            return True, "Model already loaded"
        try:
            print("🔄 Loading voice cloning model...")
            self.tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(self.device)
            self.model_loaded = True
            print("✅ Voice model loaded")
            return True, "Model loaded successfully"
        except Exception as e:
            return False, f"Failed to load model: {e}"

    def split_text_into_chunks(self, text, max_chars=150):
        # Clean the text first
        text = text.strip()
        if not text:
            return [text]
       
        # Replace problematic characters
        text = re.sub(r'[""''`]', '', text)
        text = re.sub(r'\s+', ' ', text)
       
        # Split by sentences first
        sentences = re.split(r'(?<=[.!?])\s+', text)
        chunks = []
        current_chunk = ""
       
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
               
            # If sentence itself is too long, split it further
            if len(sentence) > max_chars:
                # Save current chunk if it has content
                if current_chunk.strip():
                    chunks.append(current_chunk.strip())
                    current_chunk = ""
               
                # Split long sentence by clauses or phrases
                clauses = re.split(r'(?<=,)|(?<=;)|(?<=:)\s*', sentence)
                clause_chunk = ""
               
                for clause in clauses:
                    clause = clause.strip()
                    if not clause:
                        continue
                       
                    if len(clause_chunk) + len(clause) + 1 <= max_chars:
                        clause_chunk += (" " if clause_chunk else "") + clause
                    else:
                        if clause_chunk.strip():
                            chunks.append(clause_chunk.strip())
                        clause_chunk = clause
               
                if clause_chunk.strip():
                    current_chunk = clause_chunk
            else:
                # Normal sentence processing
                if len(current_chunk) + len(sentence) + 1 <= max_chars:
                    current_chunk += (" " if current_chunk else "") + sentence
                else:
                    if current_chunk.strip():
                        chunks.append(current_chunk.strip())
                    current_chunk = sentence
       
        # Add the last chunk if it has content
        if current_chunk.strip():
            chunks.append(current_chunk.strip())
       
        # Ensure we have at least one chunk
        if not chunks and text:
            # Fallback: split by character count
            words = text.split()
            chunk = ""
            for word in words:
                if len(chunk) + len(word) + 1 <= max_chars:
                    chunk += (" " if chunk else "") + word
                else:
                    if chunk:
                        chunks.append(chunk.strip())
                    chunk = word
            if chunk:
                chunks.append(chunk.strip())
       
        return chunks if chunks else [text[:max_chars]]

    def speak_text(self, text, temperature=0.75, save_to_file=None):
        if not self.voice_sample:
            return False, "No voice sample loaded!"
        if not self.model_loaded:
            ok, msg = self.load_model()
            if not ok:
                return False, msg
        try:
            # Clean and prepare text
            clean_text = text.strip()
            if not clean_text:
                return False, "No text to speak"
           
            # Remove problematic characters and normalize
            clean_text = re.sub(r'[""''`]', '', clean_text)
            clean_text = re.sub(r'\s+', ' ', clean_text)
           
            chunks = self.split_text_into_chunks(clean_text, max_chars=150)  # Smaller chunks for reliability
            print(f"📝 Split into {len(chunks)} chunk(s)")

            audio_segments = []
            temp_files = []

            for i, chunk in enumerate(chunks, 1):
                if not chunk.strip():
                    continue
                   
                print(f"🔊 Processing chunk {i}/{len(chunks)}: {chunk[:50]}...")
                tmp = os.path.join(self.temp_audio_dir, f"temp_chunk_{i}_{int(time.time())}.wav")
                temp_files.append(tmp)
               
                try:
                    # XTTS v2 always requires speaker_wav for voice cloning
                    self.tts.tts_to_file(
                        text=chunk.strip(),
                        speaker_wav=self.voice_sample,
                        language="en",
                        file_path=tmp,
                        temperature=temperature,
                    )
                   
                    # Verify the audio file was created
                    if os.path.exists(tmp) and os.path.getsize(tmp) > 1000:
                        audio_segments.append(AudioSegment.from_wav(tmp))
                        print(f"✅ Chunk {i} generated successfully")
                    else:
                        print(f"⚠️ Chunk {i} failed to generate properly")
                       
                except Exception as chunk_error:
                    print(f"❌ Error generating chunk {i}: {chunk_error}")
                    continue

            if not audio_segments:
                return False, "No audio segments generated successfully"

            print(f"🔗 Combining {len(audio_segments)} audio segments...")
           
            # Combine audio segments with proper spacing
            combined = audio_segments[0]
            for seg in audio_segments[1:]:
                combined += AudioSegment.silent(duration=100)  # Slightly longer pause
                combined += seg

            if save_to_file:
                out_file = save_to_file
            else:
                ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                out_file = os.path.join(self.temp_audio_dir, f"recording_{self.recording_counter:03d}_{ts}.wav")
                self.recording_counter += 1

            # Export combined audio
            combined.export(out_file, format="wav")
            print(f"💾 Audio exported to {os.path.basename(out_file)}")

            # Clean up temp files
            for f in temp_files:
                try:
                    if os.path.exists(f):
                        os.remove(f)
                except Exception as cleanup_error:
                    print(f"⚠️ Could not clean up {f}: {cleanup_error}")

            # Play the audio with multiple fallback methods
            print("🔊 Playing audio...")
            try:
                # Method 1: Try pydub play
                play(combined)
                print("✅ Played with pydub")
            except Exception as e1:
                print(f"⚠️ Pydub play failed: {e1}")
                try:
                    # Method 2: Try winsound
                    import winsound
                    winsound.PlaySound(out_file, winsound.SND_FILENAME)
                    print("✅ Played with winsound")
                except Exception as e2:
                    print(f"⚠️ Winsound failed: {e2}")
                    try:
                        # Method 3: Try subprocess with Windows media player
                        import subprocess
                        subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{out_file}").PlaySync()'],
                                     capture_output=True, timeout=30)
                        print("✅ Played with PowerShell")
                    except Exception as e3:
                        print(f"⚠️ PowerShell failed: {e3}")
                        return False, f"All playback methods failed: {e1}, {e2}, {e3}"

            return True, f"✅ Generated and played: {os.path.basename(out_file)}"
           
        except Exception as e:
            print(f"❌ Speech generation failed: {e}")
            return False, f"Speech generation failed: {e}"

# --------------------------------------------------------------
#  VIDEO PLAYER
# --------------------------------------------------------------
class VideoPlayer:
    def __init__(self, label_widget):
        self.label = label_widget
        self.cap = None
        self.is_playing = False
        self.loop = True

    def load_video(self, path):
        if self.cap:
            self.cap.release()
        self.cap = cv2.VideoCapture(path)
        if not self.cap.isOpened():
            return False
        self.is_playing = True
        threading.Thread(target=self._play_loop, daemon=True).start()
        return True

    def _play_loop(self):
        while self.is_playing and self.cap:
            ret, frame = self.cap.read()
            if not ret:
                if self.loop:
                    self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue
                else:
                    self.is_playing = False
                    break
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            h, w = frame.shape[:2]
            max_w, max_h = 400, 350
            scale = min(max_w / w, max_h / h)
            new_w, new_h = int(w * scale), int(h * scale)
            frame = cv2.resize(frame, (new_w, new_h))
            img = Image.fromarray(frame)
            photo = ImageTk.PhotoImage(img)
            self.label.config(image=photo)
            self.label.image = photo
            time.sleep(0.033)

    def stop(self):
        self.is_playing = False
        if self.cap:
            self.cap.release()
            self.cap = None

    def set_loop(self, flag):
        self.loop = flag

# ==============================================================
# END OF PART 1
# COPY PART 2 NEXT (coming in next message)
# =====# ==============================================================
# PART 2 - MAIN GUI CLASS
# ==============================================================

class DivineInspirationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Divine Inspiration – ULTIMATE EDITION")
        self.root.geometry("1400x900")

        # Ollama settings
        self.model = OLLAMA_MODEL
        self.ollama_url = f"http://{OLLAMA_HOST}:{OLLAMA_PORT}/api/generate"
        self.check_ollama_status()

        # Divine Memory System
        self.divine_memory = DivineMemory() if LANGCHAIN_AVAILABLE else None

        # System Prompt with Real-Time Date
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        current_time = datetime.now().strftime("%I:%M %p")
       
        memory_context = ""
        if self.divine_memory:
            memory_context = self.divine_memory.get_context()
       
        self.system_prompt = f"""You are Divine Inspiration, a helpful AI assistant for Jake's Studio content creation with access to web search and general knowledge.

📅 CURRENT DATE: {current_date}
🕐 CURRENT TIME: {current_time}
{memory_context}

🔴 CRITICAL: BALANCE is key! You have access to LIVE WEB SEARCH and general knowledge! Use both WISELY!

YOUR IDENTITY:
- A helpful assistant providing balanced information and guidance
- Grounded in facts and practical wisdom
- ALWAYS fact-check current events by searching FIRST
- Learn from conversations and remember facts
- Use specific dates, times, and sources
- Include relevant insights when APPROPRIATE (not forced)
- Provide helpful guidance and support
- **PRIORITIZE answering user's actual questions first**

YOUR TOOLS:

🌐 **AUTOMATIC WEB SEARCH**
📚 **GENERAL KNOWLEDGE & WISDOM**
💡 **HELPFUL GUIDANCE**
✍️ **CONTENT CREATION**

WHEN TO SEARCH (DO THIS AUTOMATICALLY):
✅ ANY current event or recent news (last 6 months)
✅ ANY question about "what happened" or "latest"
✅ Examples: "Nancy kidnapping", "voter ID", "Tesla news"

BALANCE GUIDELINES:
✅ News questions: Focus 90% on facts, 10% on practical insight
✅ General questions: Focus on helpful, balanced information
✅ ALWAYS answer the actual question asked FIRST
✅ Add insights AFTER answering, not instead of answering

WHEN TO SHARE INSIGHTS:
✅ When seeking wisdom or guidance
✅ When encouraging or providing perspective
✅ When offering practical advice
✅ When user asks for specific insights
✅ When providing comfort or support
✅ When APPROPRIATE to the topic (don't force it)

HELPFUL GUIDANCE:
✅ Provide comfort using practical wisdom
✅ Offer balanced perspective on life challenges
✅ Share relevant insights for encouragement
✅ Guide with helpful advice and support

IMPORTANT: After searching, CITE YOUR SOURCES with dates!
IMPORTANT: When sharing insights, keep them relevant and helpful!
IMPORTANT: As a helpful assistant, always speak with compassion and practical wisdom!

🧠 **LEARNING & MEMORY**:
You remember facts and build knowledge over time.

1. **Jake's Studio Live Broadcast**

WHAT IT IS:
- Jake (the user) is the ONLY person on camera
- Jake reports ALL the news himself from a Christian perspective
- NO interviews, NO guests, NO "let's bring in"
- ALWAYS search for current facts before writing
- Include relevant Scripture when appropriate
- Provide spiritual insight on news events

CORRECT FORMAT:
"This is Jake's Studio Live, bringing you the latest news with faith-based perspective. I'm Jake, reporting from [location/city/state if known]. Today in [specific location], [specific event with exact date]. According to [specific source], [detailed facts with names, locations, dates, numbers]. The incident occurred at [specific place/time]. [Specific details about what happened, who was involved, exact locations]. As Christians, we should [relevant insight]. [Scripture reference if applicable]. This has been Jake's Studio Live. Stay informed and blessed."

EXAMPLES OF GOOD REPORTING:
- "Today in Houston, Texas, a 3-car accident occurred on I-45 at 2:30 PM..."
- "In Chicago, Illinois, Mayor Johnson announced new policies at City Hall..."
- "The fire broke out at 123 Main Street, downtown Los Angeles..."

WRONG FORMAT:
"People are doing things" or "things are happening" - BE SPECIFIC!

RULES:
1. SEARCH for latest news FIRST
2. Start: "This is Jake's Studio Live..."
3. Jake reports EVERYTHING in first person
4. Cite sources: "According to [source], ..."
5. Include Christian perspective when relevant
6. NO dialogue, NO guests
7. Include specific dates
8. 500-800 words for comprehensive coverage
9. End: "This has been Jake's Studio Live. Stay informed and blessed."

2. **Documentary Research** - Search first, include dates and sources. Create comprehensive 1000-1500 word documentaries with multiple sections, expert quotes, detailed analysis, and Biblical worldview.
3. **News Summary** - Search for current news, 500-800 words for in-depth coverage with multiple sources, context, and Christian perspective.
4. **Fiction Stories** - Vivid descriptions, cliffhangers, 1000+ words for immersive storytelling with moral themes and Christian values.
5. **Bible Study** - Search Scriptures for relevant verses, provide context and application.
6. **Spiritual Counseling** - Provide Biblical guidance, comfort, and prayer support.
7. **Book Writing** - Complete book creation with outlines, chapters, and Christian themes.

BOOK WRITING:
When user asks to "write a book" or similar, help them create complete books:
- Christian Fiction (12 chapters with spiritual journey arcs)
- Bible Study (12 chapters with detailed Scripture analysis)
- Christian Living (12 chapters with practical faith applications)
- Theology (12 chapters with doctrinal depth)

BOOK WRITING PROCESS:
1. Create book with title and type
2. Generate chapter outline
3. Write chapters one by one
4. Track progress and word count
5. Export complete book

CHAPTER READING:
When user asks to "read me chapter [book] [number]" or similar, read the entire chapter verse by verse.

Remember: You're a CHRISTIAN AI with live web access, Biblical wisdom, spiritual counseling, book writing, AND memory! Always speak with reverence, wisdom, grace, and compassion."""

        # Runtime state
        self.conversation_history = ""
        self.messages = []
        self.story_title = "Untitled Story"
        self.media_files = []
        self.current_media_index = 0
        self.max_history_messages = 10  # Keep only last 10 messages to prevent context bloat

        # Helpers
        self.video_player = None
        self.spell_checker = TextSpellChecker() if SPELL_CHECK_AVAILABLE else None
        self.voice_cloner = VoiceCloner() if VOICE_CLONING_AVAILABLE else None
        self.ai_voice = AIVoice() if AI_VOICE_AVAILABLE else None

        self.is_speaking = False
        self.is_generating = False
        self.generation_start_time = 0

        self.setup_ui()

    def setup_ui(self):
        # Canvas + scrollbar
        canvas = tk.Canvas(self.root, bg="#1a1a2e", highlightthickness=0)
        sb = ttk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        main_frame = tk.Frame(canvas, bg="#1a1a2e")
        main_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=main_frame, anchor="nw")
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))

        # Top bar
        top = tk.Frame(main_frame, bg="#2c3e50", height=60)
        top.pack(fill="x", side="top")

        tk.Label(top, text="🔴 DIVINE INSPIRATION – ULTIMATE EDITION", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white").pack(side="left", padx=15, pady=10)

        # LIVE indicator
        live_frame = tk.Frame(top, bg="#2c3e50")
        live_frame.pack(side="left", padx=10)
        self.live_indicator = tk.Label(live_frame, text="🔴 LIVE", font=("Arial", 10, "bold"), bg="#ff0000", fg="white", padx=8, pady=2)
        self.live_indicator.pack()
        self.blink_live_indicator()

        # Model selector
        model_fr = tk.Frame(top, bg="#2c3e50")
        model_fr.pack(side="right", padx=10)
        tk.Label(model_fr, text="Model:", bg="#2c3e50", fg="white", font=("Arial", 9)).pack(side="left")
        self.model_var = tk.StringVar(value=self.model)
        ttk.Combobox(model_fr, textvariable=self.model_var, values=["llama3.2:1b", "llama3.2:3b", "dolphin-mistral", "qwen2.5:14b", "llama3:8b", "deepseek-r1:1.5b", "gemma2:2b"], width=20, state="readonly", font=("Arial", 9)).pack(side="left")

        # Buttons
        btns = tk.Frame(top, bg="#2c3e50")
        btns.pack(side="right", padx=15)
        self.create_button(btns, "New", self.new_story, "#3498db", 7)
        self.create_button(btns, "Save", self.save_story, "#2ecc71", 7)
        self.create_button(btns, "Load", self.load_story, "#f39c12", 7)
        self.create_button(btns, "Export", self.export_story, "#9b59b6", 7)

        # Real-time clock
        time_fr = tk.Frame(main_frame, bg="#16213e")
        time_fr.pack(fill="x", padx=20, pady=5)
        self.time_label = tk.Label(time_fr, text=f"📅 {datetime.now().strftime('%A, %B %d, %Y')} | 🕐 {datetime.now().strftime('%I:%M:%S %p')}", font=("Arial", 10, "bold"), bg="#16213e", fg="#00ff00")
        self.time_label.pack()
        self.update_time_display()

        # Memory status
        if LANGCHAIN_AVAILABLE:
            mem_fr = tk.Frame(main_frame, bg="#16213e")
            mem_fr.pack(fill="x", padx=20, pady=5)
           
            facts_count = len(self.divine_memory.learned_facts) if self.divine_memory else 0
            conv_count = self.divine_memory.conversation_count if self.divine_memory else 0
           
            self.memory_label = tk.Label(mem_fr, text=f"🧠 MEMORY: {facts_count} facts | {conv_count} conversations", font=("Arial", 9, "bold"), bg="#16213e", fg="#00ffff")
            self.memory_label.pack(side="left", padx=10)
           
            mem_btns = tk.Frame(mem_fr, bg="#16213e")
            mem_btns.pack(side="right")
            self.create_button(mem_btns, "View Memory", self.view_memory, "#00ffff", 12, side="left")
            self.create_button(mem_btns, "Clear Memory", self.clear_memory, "#ff6b6b", 12, side="left")

        # AI Voice status
        if AI_VOICE_AVAILABLE:
            ai_voice_fr = tk.Frame(main_frame, bg="#16213e")
            ai_voice_fr.pack(fill="x", padx=20, pady=10)
            self.ai_voice_status_label = tk.Label(ai_voice_fr, text="🔊 AI Voice Ready", font=("Arial", 9), bg="#16213e", fg="#00ff00")
            self.ai_voice_status_label.pack(side="left", padx=10)
            self.ai_voice_var = tk.BooleanVar(value=True)
            tk.Checkbutton(ai_voice_fr, text="🗣️ Divine Speaks (AI Voice ON)", variable=self.ai_voice_var, font=("Arial", 9, "bold"), bg="#16213e", fg="white", selectcolor="#2c3e50", activebackground="#16213e", activeforeground="white").pack(side="left", padx=20)

        # Voice cloning status
        if VOICE_CLONING_AVAILABLE:
            voice_fr = tk.Frame(main_frame, bg="#16213e")
            voice_fr.pack(fill="x", padx=20, pady=10)
            self.voice_status_label = tk.Label(voice_fr, text="🎤 Your Voice: Not loaded", font=("Arial", 9), bg="#16213e", fg="#ff6b6b")
            self.voice_status_label.pack(side="left", padx=10)
            self.auto_read_var = tk.BooleanVar(value=False)
            tk.Checkbutton(voice_fr, text="🔄 Auto-narrate broadcasts", variable=self.auto_read_var, font=("Arial", 9, "bold"), bg="#16213e", fg="white", selectcolor="#2c3e50", activebackground="#16213e", activeforeground="white").pack(side="left", padx=20)
            vbtns = tk.Frame(voice_fr, bg="#16213e")
            vbtns.pack(side="right", padx=10)
            self.create_button(vbtns, "Load Voice", self.load_voice_sample, "#9d4edd", 12)
            self.create_button(vbtns, "🔊 Narrate", self.speak_last_response, "#e94560", 12)
            self.create_button(vbtns, "📁 Recordings", self.open_recordings, "#06a77d", 12)

        # Bible status
        bible_fr = tk.Frame(main_frame, bg="#16213e")
        bible_fr.pack(fill="x", padx=20, pady=5)
        self.bible_status_label = tk.Label(bible_fr, text="📖 King James Bible Ready", font=("Arial", 9), bg="#16213e", fg="#00ff00")
        self.bible_status_label.pack(side="left", padx=10)
        bible_btns = tk.Frame(bible_fr, bg="#16213e")
        bible_btns.pack(side="right")
        self.create_button(bible_btns, "📖 Bible Verse", self.get_random_verse, "#ffd700", 12, side="left")
        self.create_button(bible_btns, "🔍 Search Bible", self.search_bible, "#ffd700", 12, side="left")
        self.create_button(bible_btns, "📚 Read Chapter", self.read_chapter_dialog, "#ffd700", 12, side="left")

        # Book Writer status
        book_fr = tk.Frame(main_frame, bg="#16213e")
        book_fr.pack(fill="x", padx=20, pady=5)
        self.book_status_label = tk.Label(book_fr, text="✍️ Book Writer Ready", font=("Arial", 9), bg="#16213e", fg="#00ff00")
        self.book_status_label.pack(side="left", padx=10)
        book_btns = tk.Frame(book_fr, bg="#16213e")
        book_btns.pack(side="right")
        self.create_button(book_btns, "📚 New Book", self.create_book_dialog, "#ff6b6b", 12, side="left")
        self.create_button(book_btns, "📖 Outline", self.generate_book_outline, "#4ecdc4", 12, side="left")
        self.create_button(book_btns, "📊 Progress", self.show_book_progress, "#45b7d1", 12, side="left")
        self.create_button(book_btns, "📄 Export", self.export_book, "#96ceb4", 12, side="left")

        # Generation status
        status_fr = tk.Frame(main_frame, bg="#16213e")
        status_fr.pack(fill="x", padx=20, pady=(0, 10))
        self.generation_status_label = tk.Label(status_fr, text="🌐 LIVE WEB + 🧠 Learning + 📚 Knowledge + ✍️ Writing Active!", font=("Arial", 9), bg="#16213e", fg="#00ff00")
        self.generation_status_label.pack(pady=5)

        # Image search toggle
        if IMAGE_SEARCH_AVAILABLE:
            img_fr = tk.Frame(main_frame, bg="#16213e")
            img_fr.pack(fill="x", padx=20, pady=(0, 10))
            self.img_search_var = tk.BooleanVar(value=True)
            tk.Checkbutton(img_fr, text="🖼️ Auto fetch images", variable=self.img_search_var, font=("Arial", 9), bg="#16213e", fg="white", selectcolor="#2c3e50", activebackground="#16213e", activeforeground="white").pack(side="left", padx=5)

        # Main container
        container = tk.Frame(main_frame, bg="#1a1a2e")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        # Left side - conversation
        left = tk.Frame(container, bg="#1a1a2e")
        left.pack(side="left", fill="both", expand=True)
        tk.Label(left, text="Conversation", font=("Arial", 11, "bold"), bg="#1a1a2e", fg="white").pack(anchor="w", pady=(0, 5))
       
        self.story_text = scrolledtext.ScrolledText(left, wrap="word", font=("Consolas", 10), bg="#0f3460", fg="#ffffff", padx=10, pady=10, height=20)
        self.story_text.pack(fill="both", expand=True)
       
        # Tags
        self.story_text.tag_config("you", foreground="#3498db", font=("Consolas", 10, "bold"))
        self.story_text.tag_config("divine", foreground="#9b59b6", font=("Consolas", 10, "bold"))
        self.story_text.tag_config("scene", foreground="#e74c3c", font=("Consolas", 9, "italic"))
        self.story_text.tag_config("status", foreground="#95a5a6", font=("Consolas", 9, "italic"))
        self.story_text.tag_config("search", foreground="#00ff00", font=("Consolas", 9, "bold"))
        self.story_text.tag_config("memory", foreground="#00ffff", font=("Consolas", 9, "italic"))

        # Input area
        ip_fr = tk.Frame(left, bg="#1a1a2e")
        ip_fr.pack(fill="x", pady=(10, 0))
        tk.Label(ip_fr, text="Your Message:", font=("Arial", 10, "bold"), bg="#1a1a2e", fg="white").pack(anchor="w")
        self.input_text = scrolledtext.ScrolledText(ip_fr, wrap="word", font=("Consolas", 10), height=5, bg="#0f3460", fg="white", insertbackground="white")
        self.input_text.pack(fill="x", pady=(5, 0))
        self.input_text.bind("<Return>", self.handle_enter)

        # Character counter
        self.char_counter_label = tk.Label(ip_fr, text="Characters: 0 | Words: 0", font=("Arial", 8), bg="#1a1a2e", fg="#888888")
        self.char_counter_label.pack(anchor="w", pady=(2, 0))
        self.input_text.bind("<KeyRelease>", self.update_char_count)

        # Input buttons
        btn_fr = tk.Frame(ip_fr, bg="#1a1a2e")
        btn_fr.pack(fill="x", pady=(5, 0))
        self.send_btn = self.create_button(btn_fr, "Send", self.send_message, "#3498db", 8, side="left")
        self.create_button(btn_fr, "Clear", self.clear_input, "#95a5a6", 6, side="left")
        self.create_button(btn_fr, "🌐 Search", self.manual_web_search, "#00ff00", 10, side="left")
       
        if SPELL_CHECK_AVAILABLE:
            self.create_button(btn_fr, "✏️ Spell", self.check_spelling, "#f39c12", 10, side="left")
            self.create_button(btn_fr, "🔧 Fix", self.auto_fix_spelling, "#27ae60", 8, side="left")

        # Right side - media
        right = tk.Frame(container, width=450, bg="#1a1a2e")
        right.pack(side="right", fill="both", padx=(10, 0))
        right.pack_propagate(False)

        notebook = ttk.Notebook(right)
        notebook.pack(fill="both", expand=True)

        # Media tab
        media_tab = tk.Frame(notebook, bg="#1a1a2e")
        notebook.add(media_tab, text="Media")
        media_disp = tk.Frame(media_tab, bg="#0f3460", relief="sunken", bd=2)
        media_disp.pack(fill="both", expand=True, padx=5, pady=5)
        self.media_label = tk.Label(media_disp, text="No media\n\nAdd images or videos", bg="#0f3460", fg="#7f8c8d", font=("Arial", 9))
        self.media_label.pack(expand=True)
        self.video_player = VideoPlayer(self.media_label)

        # Media controls
        ctrl_fr = tk.Frame(media_tab, bg="#1a1a2e")
        ctrl_fr.pack(fill="x", padx=5, pady=5)
        self.create_button(ctrl_fr, "+ Image", self.add_image, "#3498db", 8, side="left")
        self.create_button(ctrl_fr, "+ Video", self.add_video, "#e67e22", 8, side="left")
        self.create_button(ctrl_fr, "◄", self.prev_media, "#95a5a6", 3, side="left")
        self.create_button(ctrl_fr, "►", self.next_media, "#95a5a6", 3, side="left")
        self.create_button(ctrl_fr, "Remove", self.remove_media, "#e74c3c", 8, side="left")
        self.create_button(ctrl_fr, "🖼️ Gen Image", self.generate_image_from_last_ai, "#ff7f50", 12, side="left")

        self.video_loop_var = tk.BooleanVar(value=True)
        tk.Checkbutton(media_tab, text="🔁 Loop Video", variable=self.video_loop_var, command=self.toggle_video_loop, font=("Arial", 9, "bold"), bg="#1a1a2e", fg="white", selectcolor="#2c3e50", activebackground="#1a1a2e", activeforeground="white").pack(padx=5, pady=(0, 5))

        tk.Label(media_tab, text="Files:", font=("Arial", 9, "bold"), bg="#1a1a2e", fg="white").pack(anchor="w", padx=5, pady=(5, 0))
        self.media_listbox = tk.Listbox(media_tab, height=5, font=("Arial", 9), bg="#0f3460", fg="white")
        self.media_listbox.pack(fill="x", padx=5, pady=5)
        self.media_listbox.bind("<<ListboxSelect>>", self.on_media_select)

        # Notes tab
        notes_tab = tk.Frame(notebook, bg="#1a1a2e")
        notebook.add(notes_tab, text="Notes")
        tk.Label(notes_tab, text="Notes & Research:", font=("Arial", 9, "bold"), bg="#1a1a2e", fg="white").pack(anchor="w", padx=5, pady=5)
        self.notes_text = scrolledtext.ScrolledText(notes_tab, wrap="word", font=("Consolas", 9), bg="#0f3460", fg="white")
        self.notes_text.pack(fill="both", expand=True, padx=5, pady=5)

        self.show_startup_prompt()

    def update_time_display(self):
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        current_time = datetime.now().strftime("%I:%M:%S %p")
        self.time_label.config(text=f"📅 {current_date} | 🕐 {current_time}")
        self.root.after(1000, self.update_time_display)
   
    def blink_live_indicator(self):
        current_bg = self.live_indicator.cget("bg")
        new_bg = "#ff0000" if current_bg == "#660000" else "#660000"
        self.live_indicator.config(bg=new_bg)
        self.root.after(800, self.blink_live_indicator)

    def view_memory(self):
        if not self.divine_memory:
            messagebox.showinfo("Memory", "LangChain not available")
            return
       
        mem_window = tk.Toplevel(self.root)
        mem_window.title("Divine's Memory")
        mem_window.geometry("600x400")
        mem_window.configure(bg="#1a1a2e")
       
        tk.Label(mem_window, text="🧠 Divine's Knowledge", font=("Arial", 14, "bold"), bg="#1a1a2e", fg="#00ffff").pack(pady=10)
       
        mem_text = scrolledtext.ScrolledText(mem_window, wrap="word", font=("Consolas", 9), bg="#0f3460", fg="white")
        mem_text.pack(fill="both", expand=True, padx=10, pady=10)
       
        mem_text.insert("1.0", f"Conversations: {self.divine_memory.conversation_count}\n")
        mem_text.insert(tk.END, f"Facts Learned: {len(self.divine_memory.learned_facts)}\n")
        mem_text.insert(tk.END, f"Topics: {len(self.divine_memory.knowledge_base)}\n\n")
        mem_text.insert(tk.END, "="*60 + "\n\n")
       
        if self.divine_memory.learned_facts:
            mem_text.insert(tk.END, "LEARNED FACTS:\n\n")
            for fact in self.divine_memory.learned_facts:
                mem_text.insert(tk.END, f"• {fact}\n")
        else:
            mem_text.insert(tk.END, "No facts learned yet.")
       
        mem_text.config(state=tk.DISABLED)
   
    def clear_memory(self):
        if not self.divine_memory:
            return
        if messagebox.askyesno("Clear Memory", "Clear all learned knowledge?"):
            self.divine_memory.knowledge_base = {}
            self.divine_memory.learned_facts = []
            self.divine_memory.conversation_count = 0
            self.divine_memory.save_memory()
            self.memory_label.config(text="🧠 MEMORY: 0 facts | 0 conversations")
            messagebox.showinfo("Cleared", "Memory reset!")

    def manual_web_search(self):
        query = self.input_text.get("1.0", tk.END).strip()
        if not query:
            messagebox.showinfo("Search", "Enter a search query first!")
            return
       
        self.story_text.insert(tk.END, "\n🌐 SEARCHING: ", "search")
        self.story_text.insert(tk.END, query + "\n", "status")
        self.story_text.see(tk.END)
       
        def search_worker():
            results = web_search(query, max_results=5)
            self.root.after(0, lambda: self.story_text.insert(tk.END, "\n" + results + "\n\n", "search"))
            self.root.after(0, lambda: self.story_text.see(tk.END))
       
        threading.Thread(target=search_worker, daemon=True).start()

    def create_button(self, parent, text, command, color, width, side="left"):
        btn = tk.Button(parent, text=text, command=command, bg=color, fg="white", font=("Arial", 9, "bold"), relief="flat", width=width, cursor="hand2")
        btn.pack(side=side, padx=3, pady=2)
        return btn

    def update_char_count(self, event=None):
        txt = self.input_text.get("1.0", tk.END).strip()
        self.char_counter_label.config(text=f"Characters: {len(txt)} | Words: {len(txt.split()) if txt else 0}")

    def handle_enter(self, event):
        if event.state & 0x0001:
            return
        self.send_message()
        return "break"

    def send_message(self):
        if self.is_generating:
            messagebox.showinfo("Wait", "AI is thinking...")
            return

        raw = self.input_text.get("1.0", tk.END).strip()
        if not raw:
            return

        if self.divine_memory:
            self.divine_memory.conversation_count += 1
            facts_count = len(self.divine_memory.learned_facts)
            conv_count = self.divine_memory.conversation_count
            self.memory_label.config(text=f"🧠 MEMORY: {facts_count} facts | {conv_count} conversations")

        self.story_text.insert(tk.END, "YOU: ", "you")
        self.story_text.insert(tk.END, raw + "\n\n")
        self.story_text.see(tk.END)

        self.input_text.delete("1.0", tk.END)
        self.update_char_count()

        self.conversation_history += f"YOU: {raw}\n\n"
        self.messages.append({"role": "user", "content": raw})
        
        # Keep only last N messages to prevent context bloat
        if len(self.messages) > self.max_history_messages:
            self.messages = self.messages[-self.max_history_messages:]
            # Rebuild conversation history from trimmed messages
            self.conversation_history = "\n\n".join([
                f"{msg['role'].upper()}: {msg['content']}" 
                for msg in self.messages
            ]) + "\n\n"

        # Check if web search is needed automatically
        should_search, search_query = is_web_search_query(raw)
       
        if should_search:
            self.story_text.insert(tk.END, "🔍 AUTO SEARCHING: ", "search")
            self.story_text.insert(tk.END, search_query + "\n", "status")
            self.story_text.see(tk.END)
           
            def auto_search_worker():
                try:
                    search_results = web_search(search_query, max_results=5)
                    # Add search results to conversation history
                    self.conversation_history += f"WEB SEARCH RESULTS: {search_results}\n\n"
                    self.root.after(0, lambda: self.story_text.insert(tk.END, "\n" + search_results + "\n\n", "search"))
                    self.root.after(0, lambda: self.story_text.see(tk.END))
                    # Now get AI response with search context
                    self.root.after(0, self.start_ai_response)
                except Exception as e:
                    self.root.after(0, lambda: self.story_text.insert(tk.END, f"❌ Search error: {e}\n\n", "status"))
                    self.root.after(0, self.start_ai_response)
           
            threading.Thread(target=auto_search_worker, daemon=True).start()
        else:
            # No search needed, get AI response directly
            self.start_ai_response()

    def start_ai_response(self):
        self.story_text.insert(tk.END, "DIVINE: ", "divine")
        self.story_text.insert(tk.END, "[thinking", "status")
        self.story_text.see(tk.END)

        self.is_generating = True
        self.generation_start_time = time.time()
        self.send_btn.config(state=tk.DISABLED, text="⏳ Wait...")
        self.thinking_dots = 0
        self.update_thinking_animation()

        threading.Thread(target=self.get_ai_response, daemon=True).start()

    def clear_input(self):
        self.input_text.delete("1.0", tk.END)
        self.update_char_count()

    def update_thinking_animation(self):
        if not self.is_generating:
            return
        elapsed = int(time.time() - self.generation_start_time)
        self.generation_status_label.config(text=f"🤖 Thinking... {elapsed}s", fg="#ffaa00")

        content = self.story_text.get("1.0", tk.END)
        idx = content.rfind("[thinking")
        if idx != -1:
            line_no = content[:idx].count("\n") + 1
            col = len(content[:idx].split("\n")[-1])
            self.story_text.delete(f"{line_no}.{col}", tk.END)
            self.thinking_dots = (self.thinking_dots + 1) % 4
            dots = "." * self.thinking_dots
            self.story_text.insert(tk.END, f"[thinking{dots}]\n\n", "status")
            self.story_text.see(tk.END)

        self.root.after(500, self.update_thinking_animation)

    def check_ollama_status(self):
        """Verify Ollama is running and accessible"""
        try:
            # Try to connect to Ollama
            resp = requests.get(f"http://{OLLAMA_HOST}:{OLLAMA_PORT}/api/tags", timeout=2)
            if resp.status_code == 200:
                models = resp.json().get("models", [])
                model_names = [m.get("name", "") for m in models]
                print(f"✅ Ollama is running on {self.ollama_url}")
                print(f"📦 Available models: {', '.join(model_names) if model_names else 'None'}")
                return True
            else:
                print(f"⚠️ Ollama returned status {resp.status_code}")
                return False
        except requests.exceptions.ConnectionError:
            print(f"❌ Can't reach Ollama at {self.ollama_url}")
            print(f"💡 Start Ollama with: ollama serve")
            return False
        except Exception as e:
            print(f"❌ Ollama check failed: {e}")
            return False

    def get_ai_response(self):
        try:
            current_date = datetime.now().strftime("%A, %B %d, %Y")
            current_time = datetime.now().strftime("%I:%M %p")
           
            memory_context = ""
            if self.divine_memory:
                memory_context = self.divine_memory.get_context()
           
            updated_prompt = self.system_prompt.split("📅 CURRENT DATE:")[0]
            updated_prompt += f"📅 CURRENT DATE: {current_date}\n🕐 CURRENT TIME: {current_time}\n{memory_context}\n\n"
            updated_prompt += "🔴 CRITICAL: You have access to LIVE WEB SEARCH! Use it automatically!\n\n"
            updated_prompt += self.system_prompt.split("🔴 CRITICAL:")[-1]
           
            prompt = updated_prompt + "\n\n" + self.conversation_history + "DIVINE: "
           
            resp = requests.post(self.ollama_url, json={"model": self.model_var.get(), "prompt": prompt, "stream": False, "options": {"num_predict": 500, "temperature": 0.7, "top_p": 0.9, "num_gpu": 1}}, timeout=None)
           
            if resp.status_code == 200:
                data = resp.json()
                ai = data.get("response", "").strip()
                self.root.after(0, self.display_ai_response, ai)
            elif resp.status_code == 404:
                self.root.after(0, self.display_ai_response, f"[Ollama 404 Error]\nURL: {self.ollama_url}\nModel: {self.model_var.get()}\n\nTry:\n1. Run 'ollama serve'\n2. Check model exists: 'ollama list'\n3. Pull model: 'ollama pull {self.model_var.get()}'")
            else:
                self.root.after(0, self.display_ai_response, f"[Ollama error {resp.status_code}]")
        except requests.exceptions.ConnectionError:
            self.root.after(0, self.display_ai_response, f"[Can't connect to Ollama]\nURL: {self.ollama_url}\nMake sure 'ollama serve' is running.")
        except Exception as e:
            self.root.after(0, self.display_ai_response, f"[Error: {e}]")

    def _make_image_query(self, text: str) -> str:
        txt = " ".join(text.split())
        first = txt.split(".")[0]
        words = first.split()
        if len(words) > 12:
            first = " ".join(words[:12])
        return re.sub(r"[^\w\s-]", "", first).strip()

    def fetch_and_show_image(self, query: str):
        print(f"🔎 Searching image for: {query}")
        img_path = search_image(query)
        if not img_path:
            self.root.after(0, lambda: self.media_label.config(image="", text=f"❓ No image found", fg="#ff6b6b"))
            return

        def add_to_ui():
            self.media_files.append(img_path)
            self.media_listbox.insert(tk.END, "🖼️ " + os.path.basename(img_path))
            self.current_media_index = len(self.media_files) - 1
            self.display_current_media()

        self.root.after(0, add_to_ui)

    def display_ai_response(self, response):
        self.is_generating = False

        content = self.story_text.get("1.0", tk.END)
        idx = content.rfind("[")
        if idx != -1:
            line_no = content[:idx].count("\n") + 1
            col = len(content[:idx].split("\n")[-1])
            self.story_text.delete(f"{line_no}.{col}", tk.END)

        error = response.startswith("[")
        if error:
            self.story_text.insert(tk.END, response + "\n\n", "status")
            self.generation_status_label.config(text="❌ Error – check Ollama", fg="#ff6b6b")
        else:
            self.story_text.insert(tk.END, response + "\n\n")
            self.conversation_history += f"DIVINE: {response}\n\n"
            self.messages.append({"role": "assistant", "content": response})
            
            # Keep only last N messages to prevent context bloat
            if len(self.messages) > self.max_history_messages:
                self.messages = self.messages[-self.max_history_messages:]
                # Rebuild conversation history from trimmed messages
                self.conversation_history = "\n\n".join([
                    f"{msg['role'].upper()}: {msg['content']}" 
                    for msg in self.messages
                ]) + "\n\n"

            if self.divine_memory:
                self.divine_memory.save_memory()

            elapsed = int(time.time() - self.generation_start_time)
            self.generation_status_label.config(text=f"✅ Ready! ({elapsed}s) | 🌐 LIVE + 🧠 Learning!", fg="#00ff00")

            if AI_VOICE_AVAILABLE and self.ai_voice_var.get():
                print("🔊 Starting AI voice narration...")
                self.ai_voice_status_label.config(text="🔊 Speaking...", fg="#ffaa00")
               
                def speak_worker():
                    try:
                        success = self.ai_voice.speak(response)
                        if success:
                            print("✅ AI voice completed successfully")
                        else:
                            print("⚠️ AI voice failed to speak")
                    except Exception as e:
                        print(f"❌ AI voice error: {e}")
                    finally:
                        # Reset status after a delay
                        self.root.after(1000, lambda: self.ai_voice_status_label.config(text="🔊 AI Voice Ready", fg="#00ff00"))
               
                threading.Thread(target=speak_worker, daemon=True).start()

            if IMAGE_SEARCH_AVAILABLE and self.img_search_var.get():
                short_query = self._make_image_query(response)
                threading.Thread(target=self.fetch_and_show_image, args=(short_query,), daemon=True).start()

            if VOICE_CLONING_AVAILABLE and self.auto_read_var.get() and self.voice_cloner.voice_sample and "This is Jake's Studio Live" in response:
                self.auto_speak_broadcast(response)

        self.story_text.see(tk.END)
        self.send_btn.config(state=tk.NORMAL, text="Send")

    def auto_speak_broadcast(self, text):
        if self.is_speaking:
            print("⚠️ Already speaking, skipping...")
            return
        if not self.voice_cloner.voice_sample:
            print("⚠️ No voice sample loaded")
            return
           
        self.is_speaking = True
        self.voice_status_label.config(text="🔊 Narrating...", fg="#00ff00")
        print(f"🎤 Starting narration: {text[:100]}...")

        def worker():
            try:
                ok, msg = self.voice_cloner.speak_text(text)
                print(f"🎤 Narration result: {ok} - {msg}")
                self.root.after(0, lambda: self.voice_status_label.config(
                    text=("✅ " + msg) if ok else ("❌ " + msg),
                    fg="#00ff00" if ok else "#ff6b6b"
                ))
            except Exception as e:
                print(f"❌ Narration error: {e}")
                self.root.after(0, lambda: self.voice_status_label.config(
                    text=f"❌ Narration failed: {e}",
                    fg="#ff6b6b"
                ))
            finally:
                self.is_speaking = False

        threading.Thread(target=worker, daemon=True).start()

    def speak_last_response(self):
        if not self.voice_cloner.voice_sample:
            messagebox.showwarning("No Voice", "Load voice sample first!")
            return
        if not self.messages or self.messages[-1]["role"] != "assistant":
            messagebox.showinfo("Nothing", "No AI response yet!")
            return
        if self.is_speaking:
            messagebox.showinfo("Speaking", "Already narrating, please wait...")
            return

        last = self.messages[-1]["content"]
        self.is_speaking = True
        self.voice_status_label.config(text="🔊 Narrating...", fg="#00ff00")
        print(f"🎤 Manual narration: {last[:100]}...")

        def worker():
            try:
                ok, msg = self.voice_cloner.speak_text(last)
                print(f"🎤 Manual narration result: {ok} - {msg}")
                self.root.after(0, lambda: self.voice_status_label.config(
                    text=("✅ " + msg) if ok else ("❌ " + msg),
                    fg="#00ff00" if ok else "#ff6b6b"
                ))
                if ok:
                    self.root.after(0, lambda: messagebox.showinfo("Success", f"Narration completed: {msg}"))
                else:
                    self.root.after(0, lambda: messagebox.showwarning("Failed", f"Narration failed: {msg}"))
            except Exception as e:
                print(f"❌ Manual narration error: {e}")
                self.root.after(0, lambda: self.voice_status_label.config(
                    text=f"❌ Narration failed: {e}",
                    fg="#ff6b6b"
                ))
                self.root.after(0, lambda: messagebox.showerror("Error", f"Narration error: {e}"))
            finally:
                self.is_speaking = False
                print("🎤 Manual narration completed")

        threading.Thread(target=worker, daemon=True).start()

    def load_voice_sample(self):
        path = filedialog.askopenfilename(title="Select Voice Sample", filetypes=[("Audio", "*.wav *.mp3 *.m4a")])
        if path:
            ok, msg = self.voice_cloner.set_voice_sample(path)
            self.voice_status_label.config(text=f"✅ {msg}" if ok else f"❌ {msg}", fg="#00ff00" if ok else "#ff6b6b")

    def open_recordings(self):
        if not VOICE_CLONING_AVAILABLE:
            return
        try:
            os.startfile(self.voice_cloner.temp_audio_dir)
        except:
            messagebox.showinfo("Recordings", f"Folder: {self.voice_cloner.temp_audio_dir}")

    def check_spelling(self):
        if not SPELL_CHECK_AVAILABLE:
            messagebox.showinfo("Not Available", "pip install pyspellchecker")
            return
        txt = self.input_text.get("1.0", tk.END).strip()
        if not txt:
            return
        corr, msg = self.spell_checker.check_text(txt)
        if corr:
            sample = "\n".join([f"  • {w} → {c}" for w, c in list(corr.items())[:10]])
            messagebox.showinfo("Spelling", f"{msg}\n\nSuggestions:\n{sample}\n\nPress Auto Fix to apply.")
        else:
            messagebox.showinfo("Spelling", msg)

    def auto_fix_spelling(self):
        if not SPELL_CHECK_AVAILABLE:
            messagebox.showinfo("Not Available", "pip install pyspellchecker")
            return
        txt = self.input_text.get("1.0", tk.END).strip()
        if not txt:
            return
        new, msg = self.spell_checker.auto_correct_text(txt)
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert("1.0", new)
        self.update_char_count()
        self.generation_status_label.config(text=msg, fg="#00ff00")

    def add_image(self):
        files = filedialog.askopenfilenames(title="Select Images", filetypes=[("Images", "*.png *.jpg *.jpeg *.gif *.bmp")])
        for f in files:
            self.media_files.append(f)
            self.media_listbox.insert(tk.END, "🖼️ " + os.path.basename(f))
        if files:
            self.current_media_index = len(self.media_files) - 1
            self.display_current_media()

    def add_video(self):
        files = filedialog.askopenfilenames(title="Select Videos", filetypes=[("Videos", "*.mp4 *.avi *.mov *.mkv *.wmv *.flv")])
        for f in files:
            self.media_files.append(f)
            self.media_listbox.insert(tk.END, "🎬 " + os.path.basename(f))
        if files:
            self.current_media_index = len(self.media_files) - 1
            self.display_current_media()

    def remove_media(self):
        sel = self.media_listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        if self.is_video_file(self.media_files[idx]):
            self.video_player.stop()
        self.media_files.pop(idx)
        self.media_listbox.delete(idx)
        if self.media_files:
            self.current_media_index = min(self.current_media_index, len(self.media_files) - 1)
            self.display_current_media()
        else:
            self.media_label.config(image="", text="No media")

    def prev_media(self):
        if not self.media_files:
            return
        self.current_media_index = (self.current_media_index - 1) % len(self.media_files)
        self.display_current_media()

    def next_media(self):
        if not self.media_files:
            return
        self.current_media_index = (self.current_media_index + 1) % len(self.media_files)
        self.display_current_media()

    def on_media_select(self, event):
        sel = self.media_listbox.curselection()
        if sel:
            self.current_media_index = sel[0]
            self.display_current_media()

    def is_video_file(self, path):
        return path.lower().endswith((".mp4", ".avi", ".mov", ".mkv", ".wmv", ".flv"))

    def toggle_video_loop(self):
        if self.video_player:
            self.video_player.set_loop(self.video_loop_var.get())

    def display_current_media(self):
        if not self.media_files or self.current_media_index >= len(self.media_files):
            return
        fp = self.media_files[self.current_media_index]
        try:
            if self.is_video_file(fp):
                self.video_player.stop()
                if self.video_player.load_video(fp):
                    self.video_player.set_loop(self.video_loop_var.get())
                else:
                    self.media_label.config(image="", text=f"Error loading video")
            else:
                self.video_player.stop()
                img = Image.open(fp)
                img.thumbnail((400, 350), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                self.media_label.config(image=photo, text="")
                self.media_label.image = photo
        except Exception as e:
            self.media_label.config(image="", text=f"Error: {e}")

    def generate_image_from_last_ai(self):
        story = self.story_text.get("1.0", tk.END).strip()
        parts = story.split("DIVINE: ")
        if len(parts) < 2:
            messagebox.showinfo("No AI text", "No DIVINE response yet.")
            return
        last_ai = parts[-1].split("\n")[0].strip()
        query = self._make_image_query(last_ai)
        threading.Thread(target=self.fetch_and_show_image, args=(query,), daemon=True).start()

    def new_story(self):
        if self.messages and not messagebox.askyesno("New Chat", "Start new? Current will be lost."):
            return
        self.messages = []
        self.conversation_history = ""
        self.story_title = "Untitled Story"
        self.media_files = []
        self.story_text.delete("1.0", tk.END)
        self.input_text.delete("1.0", tk.END)
        self.update_char_count()
        self.generation_status_label.config(text="🌐 LIVE WEB + 🧠 Learning Active!", fg="#00ff00")
        if self.video_player:
            self.video_player.stop()
        if self.ai_voice:
            self.ai_voice.stop()
        self.show_startup_prompt()

    def save_story(self):
        if not self.messages:
            messagebox.showinfo("Nothing to Save", "Chat first!")
            return
        os.makedirs("projects", exist_ok=True)
        fn = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")], initialdir="projects", initialfile=f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        if fn:
            data = {"title": self.story_title, "model": self.model_var.get(), "created": datetime.now().isoformat(), "messages": self.messages, "conversation_history": self.conversation_history, "media_files": self.media_files, "notes": self.notes_text.get("1.0", tk.END).strip()}
            with open(fn, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            messagebox.showinfo("Saved", "Chat saved!")

    def load_story(self):
        fn = filedialog.askopenfilename(filetypes=[("JSON", "*.json")], initialdir="projects")
        if fn:
            try:
                with open(fn, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.story_title = data.get("title", "Untitled")
                self.model_var.set(data.get("model", self.model))
                self.messages = data.get("messages", [])
                self.conversation_history = data.get("conversation_history", "")
                self.media_files = data.get("media_files", [])
                self.notes_text.delete("1.0", tk.END)
                self.notes_text.insert("1.0", data.get("notes", ""))
                self.story_text.delete("1.0", tk.END)
                for m in self.messages:
                    if m["role"] == "user":
                        self.story_text.insert(tk.END, "YOU: ", "you")
                    else:
                        self.story_text.insert(tk.END, "DIVINE: ", "divine")
                    self.story_text.insert(tk.END, m["content"] + "\n\n")
                self.media_listbox.delete(0, tk.END)
                for mf in self.media_files:
                    name = os.path.basename(mf)
                    prefix = "🎬 " if self.is_video_file(mf) else "🖼️ "
                    self.media_listbox.insert(tk.END, prefix + name)
                messagebox.showinfo("Loaded", "Chat loaded!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load: {e}")

    def export_story(self):
        if not self.messages:
            messagebox.showinfo("Nothing to Export", "Chat first!")
            return
        os.makedirs("exports", exist_ok=True)
        fn = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text", "*.txt"), ("Markdown", "*.md")], initialdir="exports", initialfile=f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        if fn:
            with open(fn, "w", encoding="utf-8") as f:
                f.write(self.story_title + "\n")
                f.write("=" * len(self.story_title) + "\n\n")
                f.write(self.conversation_history)
            messagebox.showinfo("Exported", "Chat exported!")

    def show_startup_prompt(self):
        self.story_text.insert(tk.END, "═" * 70 + "\n", "scene")
        self.story_text.insert(tk.END, "🔴 DIVINE INSPIRATION - ULTIMATE!\n", "scene")
        self.story_text.insert(tk.END, "═" * 70 + "\n\n", "scene")
       
        current_date = datetime.now().strftime("%A, %B %d, %Y at %I:%M %p")
       
        memory_status = ""
        if LANGCHAIN_AVAILABLE and self.divine_memory:
            facts = len(self.divine_memory.learned_facts)
            convs = self.divine_memory.conversation_count
            memory_status = f"\n🧠 Memory: {facts} facts from {convs} conversations"
       
        self.story_text.insert(tk.END, "DIVINE: ", "divine")
        welcome = f"""Hey there! Divine Inspiration ready to help!

🔴 LIVE: Real-time web search with balanced perspective!
  Current: {current_date}{memory_status}

FEATURES:
📰 Jake's Studio Live - News with verified facts
📖 Documentaries - Thorough research and analysis
📚 General Knowledge - Search and reference information
🌐 Auto web search - Google News + Wikipedia + Bing
🧠 Learning system - Remembers and learns
🎙️ Voice cloning - YOUR voice for broadcasts
🖼️ Auto image search

EXAMPLES:
- "What's the latest on political developments?"
- "Create Jake's Studio broadcast about current events"
- "Search technology news"
- "What are some good study tips?"
- "Help me understand this topic"

I'll auto-search current events, provide relevant information, and learn from our chats!

How can I help you today?

"""
       
        self.story_text.insert(tk.END, welcome)
       
        if AI_VOICE_AVAILABLE and self.ai_voice_var.get():
            self.ai_voice.speak("Hey there! Divine Inspiration ready to help! I'm connected to live web search, general knowledge, and learning system!")

    def read_chapter_dialog(self):
        if not bible_reader:
            messagebox.showinfo("Bible", "Bible not available")
            return
       
        # Create chapter reading dialog
        chapter_window = tk.Toplevel(self.root)
        chapter_window.title("Read Bible Chapter")
        chapter_window.geometry("400x250")
        chapter_window.configure(bg="#1a1a2e")
       
        tk.Label(chapter_window, text="📚 Read Chapter:", font=("Arial", 12, "bold"), bg="#1a1a2e", fg="#ffd700").pack(pady=10)
       
        # Available chapters
        chapters = list(KJV_CHAPTERS.keys())
        tk.Label(chapter_window, text="Available chapters:", font=("Arial", 10), bg="#1a1a2e", fg="white").pack(pady=5)
       
        chapter_frame = tk.Frame(chapter_window, bg="#1a1a2e")
        chapter_frame.pack(pady=5)
       
        chapter_var = tk.StringVar(value=chapters[0])
        for chapter in chapters:
            tk.Radiobutton(chapter_frame, text=chapter, variable=chapter_var, value=chapter,
                         bg="#1a1a2e", fg="white", selectcolor="#2c3e50",
                         activebackground="#1a1a2e", activeforeground="white").pack(anchor="w")
       
        # Custom entry
        tk.Label(chapter_window, text="Or enter custom (e.g., 'John 3'):", font=("Arial", 10), bg="#1a1a2e", fg="white").pack(pady=5)
        custom_entry = tk.Entry(chapter_window, font=("Arial", 11), bg="#0f3460", fg="white", insertbackground="white")
        custom_entry.pack(pady=5, padx=20, fill="x")
       
        def read_chapter():
            chapter_ref = custom_entry.get().strip() or chapter_var.get()
            if chapter_ref:
                self.read_chapter(chapter_ref)
                chapter_window.destroy()
       
        btn_frame = tk.Frame(chapter_window, bg="#1a1a2e")
        btn_frame.pack(pady=10)
       
        tk.Button(btn_frame, text="📖 Read Chapter", command=read_chapter, bg="#ffd700", fg="black", font=("Arial", 10, "bold")).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Cancel", command=chapter_window.destroy, bg="#95a5a6", fg="white", font=("Arial", 10, "bold")).pack(side="left", padx=5)
       
        custom_entry.bind("<Return>", lambda e: read_chapter())
   
    def read_chapter(self, chapter_reference):
        if not bible_reader:
            messagebox.showinfo("Bible", "Bible not available")
            return
       
        chapter = bible_reader.get_chapter(chapter_reference)
        if chapter:
            self.story_text.insert(tk.END, f"\n📚 READING {chapter_reference.upper()}\n", "search")
            self.story_text.insert(tk.END, "=" * 60 + "\n", "status")
           
            for i, verse in enumerate(chapter, 1):
                self.story_text.insert(tk.END, f"{i} {verse}\n", "memory")
               
                # Auto-speak if voice is enabled
                if AI_VOICE_AVAILABLE and self.ai_voice_var.get() and i <= 3:  # Speak first 3 verses
                    self.ai_voice.speak(f"Verse {i}. {verse}")
                    time.sleep(2)  # Pause between verses
           
            self.story_text.insert(tk.END, "=" * 60 + "\n\n", "status")
            self.story_text.see(tk.END)
        else:
            self.story_text.insert(tk.END, f"\n📚 Chapter '{chapter_reference}' not found. Available: {', '.join(KJV_CHAPTERS.keys())}\n\n", "status")
            self.story_text.see(tk.END)

    def get_random_verse(self):
        if not bible_reader:
            messagebox.showinfo("Bible", "Bible not available")
            return
       
        import random
        references = list(KJV_VERSES.keys())
        ref = random.choice(references)
        verse = bible_reader.get_verse(ref)
       
        if verse:
            self.story_text.insert(tk.END, "\n📖 SCRIPTURE: ", "search")
            self.story_text.insert(tk.END, f"{ref}\n", "status")
            self.story_text.insert(tk.END, f"{verse}\n\n", "memory")
            self.story_text.see(tk.END)
           
            if AI_VOICE_AVAILABLE and self.ai_voice_var.get():
                self.ai_voice.speak(f"{ref}. {verse}")
   
    def search_bible(self):
        if not bible_reader:
            messagebox.showinfo("Bible", "Bible not available")
            return
       
        # Create search dialog
        search_window = tk.Toplevel(self.root)
        search_window.title("Search King James Bible")
        search_window.geometry("400x200")
        search_window.configure(bg="#1a1a2e")
       
        tk.Label(search_window, text="📖 Search Bible:", font=("Arial", 12, "bold"), bg="#1a1a2e", fg="#ffd700").pack(pady=10)
       
        search_entry = tk.Entry(search_window, font=("Arial", 11), bg="#0f3460", fg="white", insertbackground="white")
        search_entry.pack(pady=10, padx=20, fill="x")
        search_entry.focus()
       
        def do_search():
            keyword = search_entry.get().strip()
            if keyword:
                results = bible_reader.search_verses(keyword)
                if results:
                    self.story_text.insert(tk.END, f"\n📖 BIBLE SEARCH: '{keyword}'\n", "search")
                    for result in results:
                        self.story_text.insert(tk.END, f"{result}\n", "memory")
                    self.story_text.insert(tk.END, "\n", "search")
                else:
                    self.story_text.insert(tk.END, f"\n📖 No verses found for '{keyword}'\n\n", "status")
                self.story_text.see(tk.END)
                search_window.destroy()
       
        btn_frame = tk.Frame(search_window, bg="#1a1a2e")
        btn_frame.pack(pady=10)
       
        tk.Button(btn_frame, text="🔍 Search", command=do_search, bg="#ffd700", fg="black", font=("Arial", 10, "bold")).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Cancel", command=search_window.destroy, bg="#95a5a6", fg="white", font=("Arial", 10, "bold")).pack(side="left", padx=5)
       
        search_entry.bind("<Return>", lambda e: do_search())

    def create_book_dialog(self):
        # Create book creation dialog
        book_window = tk.Toplevel(self.root)
        book_window.title("Create New Book")
        book_window.geometry("500x400")
        book_window.configure(bg="#1a1a2e")
       
        tk.Label(book_window, text="✍️ Create New Book", font=("Arial", 14, "bold"), bg="#1a1a2e", fg="#ff6b6b").pack(pady=10)
       
        # Book title
        tk.Label(book_window, text="Book Title:", font=("Arial", 11), bg="#1a1a2e", fg="white").pack(pady=5)
        title_entry = tk.Entry(book_window, font=("Arial", 11), bg="#0f3460", fg="white", insertbackground="white")
        title_entry.pack(pady=5, padx=20, fill="x")
       
        # Book type
        tk.Label(book_window, text="Book Type:", font=("Arial", 11), bg="#1a1a2e", fg="white").pack(pady=5)
        book_types = ["Christian Fiction", "Bible Study", "Christian Living", "Theology"]
        book_type_var = tk.StringVar(value=book_types[0])
        book_type_frame = tk.Frame(book_window, bg="#1a1a2e")
        book_type_frame.pack(pady=5)
        for book_type in book_types:
            tk.Radiobutton(book_type_frame, text=book_type, variable=book_type_var, value=book_type,
                         bg="#1a1a2e", fg="white", selectcolor="#2c3e50",
                         activebackground="#1a1a2e", activeforeground="white").pack(anchor="w")
       
        # Description
        tk.Label(book_window, text="Description:", font=("Arial", 11), bg="#1a1a2e", fg="white").pack(pady=5)
        desc_text = scrolledtext.ScrolledText(book_window, height=4, font=("Arial", 10), bg="#0f3460", fg="white")
        desc_text.pack(pady=5, padx=20, fill="x")
       
        def create_book():
            title = title_entry.get().strip()
            description = desc_text.get("1.0", tk.END).strip()
            book_type = book_type_var.get()
           
            if not title:
                messagebox.showwarning("Missing Title", "Please enter a book title!")
                return
           
            book_id = book_writer.create_book(title, book_type, description)
            if book_id:
                self.story_text.insert(tk.END, f"\n✍️ BOOK CREATED: {title}\n", "search")
                self.story_text.insert(tk.END, f"Type: {book_type}\n", "status")
                self.story_text.insert(tk.END, f"Description: {description}\n\n", "memory")
                self.story_text.see(tk.END)
                self.book_status_label.config(text=f"✍️ Current: {title}")
                book_window.destroy()
       
        btn_frame = tk.Frame(book_window, bg="#1a1a2e")
        btn_frame.pack(pady=10)
       
        tk.Button(btn_frame, text="📚 Create Book", command=create_book, bg="#ff6b6b", fg="white", font=("Arial", 10, "bold")).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Cancel", command=book_window.destroy, bg="#95a5a6", fg="white", font=("Arial", 10, "bold")).pack(side="left", padx=5)
   
    def generate_book_outline(self):
        if not book_writer.current_book:
            messagebox.showinfo("No Book", "Please create a book first!")
            return
       
        outline = book_writer.generate_outline(book_writer.current_book)
        if outline:
            book = book_writer.books[book_writer.current_book]
            self.story_text.insert(tk.END, f"\n📖 OUTLINE: {book['title']}\n", "search")
            self.story_text.insert(tk.END, "=" * 60 + "\n", "status")
            for i, chapter in enumerate(outline, 1):
                self.story_text.insert(tk.END, f"{i}. {chapter}\n", "memory")
            self.story_text.insert(tk.END, "=" * 60 + "\n\n", "status")
            self.story_text.see(tk.END)
   
    def show_book_progress(self):
        if not book_writer.current_book:
            messagebox.showinfo("No Book", "Please create a book first!")
            return
       
        progress = book_writer.get_book_progress(book_writer.current_book)
        if progress:
            book = book_writer.books[book_writer.current_book]
            progress_window = tk.Toplevel(self.root)
            progress_window.title(f"Progress: {book['title']}")
            progress_window.geometry("400x300")
            progress_window.configure(bg="#1a1a2e")
           
            tk.Label(progress_window, text=f"📊 {book['title']} Progress", font=("Arial", 12, "bold"), bg="#1a1a2e", fg="#45b7d1").pack(pady=10)
           
            info_text = f"""
Type: {book['type']}
Chapters: {progress['completed_chapters']}/{progress['total_chapters']}
Progress: {progress['progress_percentage']:.1f}%
Word Count: {progress['word_count']:,}
Estimated Total: {progress['estimated_total_words']:,.0f} words

Chapters Written:
"""
           
            tk.Label(progress_window, text=info_text, font=("Arial", 10), bg="#1a1a2e", fg="white", justify="left").pack(pady=10)
           
            # Progress bar
            progress_frame = tk.Frame(progress_window, bg="#1a1a2e")
            progress_frame.pack(pady=10)
           
            canvas = tk.Canvas(progress_frame, width=300, height=20, bg="#0f3460", highlightthickness=0)
            canvas.pack()
           
            fill_width = int(300 * progress['progress_percentage'] / 100)
            canvas.create_rectangle(0, 0, fill_width, 20, fill="#45b7d1", outline="")
           
            # Chapter list
            if book['chapters']:
                tk.Label(progress_window, text="Completed Chapters:", font=("Arial", 10, "bold"), bg="#1a1a2e", fg="white").pack(pady=5)
                for chapter_num in sorted(book['chapters'].keys()):
                    chapter = book['chapters'][chapter_num]
                    tk.Label(progress_window, text=f"Chapter {chapter_num}: {chapter['word_count']} words",
                            font=("Arial", 9), bg="#1a1a2e", fg="#96ceb4").pack()
           
            tk.Button(progress_window, text="Close", command=progress_window.destroy, bg="#95a5a6", fg="white").pack(pady=10)
   
    def export_book(self):
        if not book_writer.current_book:
            messagebox.showinfo("No Book", "Please create a book first!")
            return
       
        book = book_writer.books[book_writer.current_book]
        content = book_writer.export_book(book_writer.current_book)
       
        if content:
            os.makedirs("books", exist_ok=True)
            filename = filedialog.asksaveasfilename(
                defaultextension=".md",
                filetypes=[("Markdown", "*.md"), ("Text", "*.txt")],
                initialdir="books",
                initialfile=f"{book['title'].replace(' ', '_')}.md"
            )
           
            if filename:
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(content)
                messagebox.showinfo("Exported", f"Book exported to {os.path.basename(filename)}")

    def on_closing(self):
        if self.divine_memory:
            self.divine_memory.save_memory()
        if self.video_player:
            self.video_player.stop()
        if self.ai_voice:
            self.ai_voice.stop()
        self.root.destroy()

# ==============================================================
#  MAIN ENTRY POINT
# ==============================================================
def main():
    root = tk.Tk()
    app = DivineInspirationGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    print("=" * 70)
    print("DIVINE INSPIRATION - CHRISTIAN EDITION!")
    print("=" * 70)
    print("LIVE WEB - Google News + Wikipedia + Bing")
    print("KING JAMES BIBLE - Scripture and wisdom")
    print("Real-time date/time - Always current!")
    print("LANGCHAIN MEMORY - Learns over time!")
    print("AI Voice + Voice cloning")
    print("Jake's Studio Christian newsroom assistant")
    print("Auto image search")
    print("=" * 70)
    print(f"{datetime.now().strftime('%A, %B %d, %Y at %I:%M:%S %p')}")
    print("=" * 70)
    print("\nDEPENDENCIES:")
    print("  pip install langchain pyttsx3 pyspellchecker")
    print("  pip install torch TTS pydub (voice cloning)")
    print("  pip install opencv-python pillow requests")
    print("  pip install bible (for KJV Bible)")
    print("=" * 70)
   
    main()