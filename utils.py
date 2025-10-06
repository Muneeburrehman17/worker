"""
SmartDoc AI Pro - Utility Functions
Professional helper functions for document analysis and AI operations
"""

import re
import hashlib
import json
from datetime import datetime
from collections import Counter
import base64

class DocumentAnalyzer:
    """Professional document analysis utilities"""
    
    @staticmethod
    def analyze_text(text):
        """Comprehensive text analysis"""
        if not text or len(text.strip()) < 5:
            return None
        
        # Basic metrics
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        paragraphs = text.split('\n\n')
        
        # Advanced metrics
        avg_word_length = sum(len(word) for word in words) / len(words) if words else 0
        avg_sentence_length = len(words) / len([s for s in sentences if s.strip()]) if sentences else 0
        
        # Readability score (simplified)
        readability_score = DocumentAnalyzer._calculate_readability(text)
        
        # Sentiment analysis (basic)
        sentiment = DocumentAnalyzer._analyze_sentiment(text)
        
        # Key topics extraction
        topics = DocumentAnalyzer._extract_topics(text)
        
        return {
            'word_count': len(words),
            'char_count': len(text),
            'sentence_count': len([s for s in sentences if s.strip()]),
            'paragraph_count': len([p for p in paragraphs if p.strip()]),
            'avg_word_length': round(avg_word_length, 2),
            'avg_sentence_length': round(avg_sentence_length, 2),
            'readability_score': readability_score,
            'readability_level': DocumentAnalyzer._get_readability_level(readability_score),
            'sentiment': sentiment,
            'topics': topics,
            'analysis_timestamp': datetime.now().isoformat()
        }
    
    @staticmethod
    def _calculate_readability(text):
        """Calculate readability score (Flesch Reading Ease approximation)"""
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        syllables = sum(DocumentAnalyzer._count_syllables(word) for word in words)
        
        if len(sentences) == 0 or len(words) == 0:
            return 0
        
        # Simplified Flesch Reading Ease formula
        score = 206.835 - (1.015 * (len(words) / len(sentences))) - (84.6 * (syllables / len(words)))
        return max(0, min(100, score))
    
    @staticmethod
    def _count_syllables(word):
        """Count syllables in a word (approximation)"""
        word = word.lower()
        vowels = 'aeiouy'
        syllable_count = 0
        previous_was_vowel = False
        
        for char in word:
            if char in vowels:
                if not previous_was_vowel:
                    syllable_count += 1
                previous_was_vowel = True
            else:
                previous_was_vowel = False
        
        if word.endswith('e'):
            syllable_count -= 1
        
        return max(1, syllable_count)
    
    @staticmethod
    def _get_readability_level(score):
        """Convert readability score to level"""
        if score >= 90:
            return "Very Easy"
        elif score >= 80:
            return "Easy"
        elif score >= 70:
            return "Fairly Easy"
        elif score >= 60:
            return "Standard"
        elif score >= 50:
            return "Fairly Difficult"
        elif score >= 30:
            return "Difficult"
        else:
            return "Very Difficult"
    
    @staticmethod
    def _analyze_sentiment(text):
        """Basic sentiment analysis"""
        positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic', 'positive', 'happy', 'love', 'best']
        negative_words = ['bad', 'terrible', 'awful', 'horrible', 'negative', 'sad', 'hate', 'worst', 'difficult', 'problem']
        
        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            return "Positive"
        elif negative_count > positive_count:
            return "Negative"
        else:
            return "Neutral"
    
    @staticmethod
    def _extract_topics(text, max_topics=5):
        """Extract key topics from text"""
        # Remove common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those'}
        
        # Extract words and filter
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
        filtered_words = [word for word in words if word not in stop_words]
        
        # Count frequency and get top topics
        word_freq = Counter(filtered_words)
        topics = [word.capitalize() for word, _ in word_freq.most_common(max_topics)]
        
        return topics if topics else ['General']

class AIAssistant:
    """AI Assistant utility functions"""
    
    @staticmethod
    def generate_response(prompt, context=None):
        """Generate intelligent response based on prompt"""
        prompt_lower = prompt.lower()
        
        # Document analysis queries
        if any(word in prompt_lower for word in ['analyze', 'analysis', 'document', 'text']):
            return "I can help you analyze documents! Upload a file or paste text in the Document Analysis tab for comprehensive analysis including readability, sentiment, and key topics extraction."
        
        # Help queries
        elif any(word in prompt_lower for word in ['help', 'how', 'what can you do']):
            return """I'm your professional AI assistant! Here's what I can do:
            
📄 **Document Analysis**: Analyze text for readability, sentiment, word count, and key topics
🤖 **Smart Chat**: Answer questions and provide assistance
📊 **Analytics**: Generate insights and visualizations from your data
🔍 **Search**: Find information in your analyzed documents
⚙️ **Tools**: Text processing, data export, and utility functions

How can I assist you today?"""
        
        # Time/date queries
        elif any(word in prompt_lower for word in ['time', 'date', 'when']):
            now = datetime.now()
            return f"Current time: {now.strftime('%H:%M:%S')}\nDate: {now.strftime('%A, %B %d, %Y')}"
        
        # Technical queries
        elif any(word in prompt_lower for word in ['code', 'programming', 'development']):
            return "I can help with technical questions! I have knowledge about programming, development, and various technologies. What specific technical topic would you like to discuss?"
        
        # Default intelligent response
        else:
            return f"""I understand you're asking about: "{prompt}"

As your professional AI assistant, I'm here to help with:
- Document analysis and text processing
- Data insights and analytics
- Technical questions and guidance
- General assistance and information

Could you provide more specific details about what you'd like to accomplish?"""
    
    @staticmethod
    def get_suggestions(context):
        """Get contextual suggestions"""
        suggestions = [
            "Analyze this document for readability",
            "What are the key topics in my text?",
            "Generate a summary of my content",
            "Show me analytics for my documents",
            "Help me improve my writing"
        ]
        return suggestions

class DataExporter:
    """Data export utilities"""
    
    @staticmethod
    def to_csv(data, filename=None):
        """Export data to CSV format"""
        if not filename:
            filename = f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        # Convert data to CSV string
        if isinstance(data, list) and data:
            headers = list(data[0].keys())
            csv_content = ','.join(headers) + '\n'
            
            for row in data:
                csv_content += ','.join(str(row.get(header, '')) for header in headers) + '\n'
            
            return csv_content, filename
        
        return None, None
    
    @staticmethod
    def to_json(data, filename=None):
        """Export data to JSON format"""
        if not filename:
            filename = f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        json_content = json.dumps(data, indent=2, default=str)
        return json_content, filename

class SecurityUtils:
    """Security and validation utilities"""
    
    @staticmethod
    def generate_session_id():
        """Generate secure session ID"""
        timestamp = str(datetime.now().timestamp())
        return hashlib.md5(timestamp.encode()).hexdigest()
    
    @staticmethod
    def validate_text_input(text, max_length=50000):
        """Validate text input"""
        if not text or not isinstance(text, str):
            return False, "Invalid text input"
        
        if len(text) > max_length:
            return False, f"Text too long (max {max_length} characters)"
        
        if len(text.strip()) < 5:
            return False, "Text too short (minimum 5 characters)"
        
        return True, "Valid input"
    
    @staticmethod
    def sanitize_filename(filename):
        """Sanitize filename for safe storage"""
        # Remove or replace unsafe characters
        safe_filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        return safe_filename[:100]  # Limit length