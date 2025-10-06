"""
Advanced SmartDoc AI Pro - Enhanced Utility Functions
Professional-grade document analysis and AI operations with advanced features
"""

import re
import hashlib
import json
import sqlite3
from datetime import datetime, timedelta
from collections import Counter, defaultdict
import base64
import numpy as np
from textblob import TextBlob
import matplotlib.pyplot as plt
from io import BytesIO
import requests

class AdvancedDocumentAnalyzer:
    """Enhanced document analysis with advanced NLP capabilities"""
    
    def __init__(self):
        self.stop_words = {
            'english': {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those'},
            'urdu': {'اور', 'کا', 'کی', 'کے', 'میں', 'سے', 'پر', 'کو', 'نے', 'ہے', 'ہیں', 'تھا', 'تھی', 'تھے'},
            'hindi': {'और', 'का', 'की', 'के', 'में', 'से', 'पर', 'को', 'ने', 'है', 'हैं', 'था', 'थी', 'थे'}
        }
    
    def comprehensive_analysis(self, text, language='english'):
        """Perform comprehensive document analysis with advanced metrics"""
        if not text or len(text.strip()) < 5:
            return None
        
        # Basic metrics
        words = text.split()
        sentences = self._split_sentences(text)
        paragraphs = [p for p in text.split('\n\n') if p.strip()]
        
        # Advanced linguistic analysis
        blob = TextBlob(text)
        
        # Readability metrics
        readability = self._calculate_advanced_readability(text)
        
        # Sentiment analysis with confidence
        sentiment_analysis = self._advanced_sentiment_analysis(text)
        
        # Topic modeling and keyword extraction
        topics = self._extract_advanced_topics(text, language)
        
        # Writing style analysis
        style_analysis = self._analyze_writing_style(text)
        
        # Complexity metrics
        complexity = self._calculate_complexity_metrics(text)
        
        # SEO analysis
        seo_metrics = self._analyze_seo_metrics(text)
        
        return {
            'basic_metrics': {
                'word_count': len(words),
                'char_count': len(text),
                'char_count_no_spaces': len(text.replace(' ', '')),
                'sentence_count': len(sentences),
                'paragraph_count': len(paragraphs),
                'avg_word_length': sum(len(word) for word in words) / len(words) if words else 0,
                'avg_sentence_length': len(words) / len(sentences) if sentences else 0,
                'avg_paragraph_length': len(words) / len(paragraphs) if paragraphs else 0
            },
            'readability': readability,
            'sentiment': sentiment_analysis,
            'topics': topics,
            'style': style_analysis,
            'complexity': complexity,
            'seo': seo_metrics,
            'language_detected': str(blob.detect_language()) if hasattr(blob, 'detect_language') else language,
            'estimated_reading_time': self._calculate_reading_time(text),
            'analysis_timestamp': datetime.now().isoformat(),
            'quality_score': self._calculate_quality_score(readability, sentiment_analysis, complexity)
        }
    
    def _split_sentences(self, text):
        """Advanced sentence splitting"""
        # Handle multiple sentence endings and abbreviations
        sentences = re.split(r'[.!?]+(?:\s+|$)', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def _calculate_advanced_readability(self, text):
        """Calculate multiple readability scores"""
        words = text.split()
        sentences = self._split_sentences(text)
        syllables = sum(self._count_syllables_advanced(word) for word in words)
        
        if not sentences or not words:
            return {'flesch_score': 0, 'grade_level': 'Unknown', 'difficulty': 'Unknown'}
        
        # Flesch Reading Ease
        flesch_score = 206.835 - (1.015 * (len(words) / len(sentences))) - (84.6 * (syllables / len(words)))
        flesch_score = max(0, min(100, flesch_score))
        
        # Flesch-Kincaid Grade Level
        fk_grade = (0.39 * (len(words) / len(sentences))) + (11.8 * (syllables / len(words))) - 15.59
        fk_grade = max(0, fk_grade)
        
        # SMOG Index (simplified)
        complex_words = sum(1 for word in words if self._count_syllables_advanced(word) >= 3)
        smog_score = 1.043 * ((complex_words * 30 / len(sentences)) ** 0.5) + 3.1291 if sentences else 0
        
        return {
            'flesch_score': round(flesch_score, 2),
            'flesch_kincaid_grade': round(fk_grade, 2),
            'smog_index': round(smog_score, 2),
            'difficulty_level': self._get_difficulty_level(flesch_score),
            'grade_level': self._get_grade_level(fk_grade),
            'reading_time_minutes': len(words) / 200  # Average reading speed
        }
    
    def _count_syllables_advanced(self, word):
        """Advanced syllable counting with better accuracy"""
        word = word.lower().strip('.,!?";')
        if not word:
            return 0
        
        vowels = 'aeiouy'
        syllable_count = 0
        previous_was_vowel = False
        
        for i, char in enumerate(word):
            if char in vowels:
                if not previous_was_vowel:
                    syllable_count += 1
                previous_was_vowel = True
            else:
                previous_was_vowel = False
        
        # Handle silent e
        if word.endswith('e') and syllable_count > 1:
            syllable_count -= 1
        
        # Handle special cases
        if word.endswith('le') and len(word) > 2 and word[-3] not in vowels:
            syllable_count += 1
        
        return max(1, syllable_count)
    
    def _advanced_sentiment_analysis(self, text):
        """Advanced sentiment analysis with confidence scores"""
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Calculate confidence based on text length and subjectivity
        confidence = min(1.0, (len(text.split()) / 100) * (1 - abs(0.5 - subjectivity)))
        
        # Determine sentiment category
        if polarity > 0.1:
            sentiment = 'Positive'
        elif polarity < -0.1:
            sentiment = 'Negative'
        else:
            sentiment = 'Neutral'
        
        # Emotional intensity
        intensity = 'Low'
        if abs(polarity) > 0.5:
            intensity = 'High'
        elif abs(polarity) > 0.2:
            intensity = 'Medium'
        
        return {
            'polarity': round(polarity, 3),
            'subjectivity': round(subjectivity, 3),
            'sentiment': sentiment,
            'confidence': round(confidence, 3),
            'intensity': intensity,
            'emotional_tone': self._get_emotional_tone(polarity, subjectivity)
        }
    
    def _extract_advanced_topics(self, text, language='english'):
        """Advanced topic extraction with TF-IDF-like scoring"""
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
        stop_words = self.stop_words.get(language, self.stop_words['english'])
        
        # Filter out stop words and short words
        filtered_words = [word for word in words if word not in stop_words and len(word) > 2]
        
        # Calculate word frequencies
        word_freq = Counter(filtered_words)
        
        # Calculate TF-IDF-like scores (simplified)
        total_words = len(filtered_words)
        scored_words = {}
        
        for word, freq in word_freq.items():
            tf = freq / total_words
            # Simplified IDF (assuming larger corpus)
            idf = np.log(1000 / (freq + 1))
            scored_words[word] = tf * idf
        
        # Get top topics
        top_topics = sorted(scored_words.items(), key=lambda x: x[1], reverse=True)[:10]
        
        return {
            'keywords': [word.capitalize() for word, _ in top_topics[:5]],
            'topic_scores': {word.capitalize(): round(score, 3) for word, score in top_topics[:10]},
            'word_frequency': dict(word_freq.most_common(20)),
            'unique_words': len(set(filtered_words)),
            'lexical_diversity': len(set(filtered_words)) / len(filtered_words) if filtered_words else 0
        }
    
    def _analyze_writing_style(self, text):
        """Analyze writing style characteristics"""
        words = text.split()
        sentences = self._split_sentences(text)
        
        # Sentence length variation
        sentence_lengths = [len(sentence.split()) for sentence in sentences]
        avg_sentence_length = np.mean(sentence_lengths) if sentence_lengths else 0
        sentence_length_std = np.std(sentence_lengths) if len(sentence_lengths) > 1 else 0
        
        # Word length analysis
        word_lengths = [len(word) for word in words]
        avg_word_length = np.mean(word_lengths) if word_lengths else 0
        
        # Punctuation analysis
        punctuation_count = sum(1 for char in text if char in '.,!?;:')
        punctuation_density = punctuation_count / len(text) if text else 0
        
        # Determine writing style
        style = 'Formal'
        if avg_sentence_length < 15:
            style = 'Conversational'
        elif avg_sentence_length > 25:
            style = 'Academic'
        
        return {
            'avg_sentence_length': round(avg_sentence_length, 2),
            'sentence_length_variation': round(sentence_length_std, 2),
            'avg_word_length': round(avg_word_length, 2),
            'punctuation_density': round(punctuation_density, 4),
            'writing_style': style,
            'formality_score': min(100, max(0, (avg_sentence_length * 2) + (avg_word_length * 10)))
        }
    
    def _calculate_complexity_metrics(self, text):
        """Calculate text complexity metrics"""
        words = text.split()
        sentences = self._split_sentences(text)
        
        # Complex word ratio (words with 3+ syllables)
        complex_words = sum(1 for word in words if self._count_syllables_advanced(word) >= 3)
        complex_word_ratio = complex_words / len(words) if words else 0
        
        # Sentence complexity
        avg_sentence_length = len(words) / len(sentences) if sentences else 0
        
        # Vocabulary sophistication (unique words ratio)
        unique_words = len(set(word.lower() for word in words))
        vocabulary_sophistication = unique_words / len(words) if words else 0
        
        # Overall complexity score
        complexity_score = (complex_word_ratio * 40) + (min(avg_sentence_length, 30) * 2) + (vocabulary_sophistication * 20)
        
        return {
            'complex_word_ratio': round(complex_word_ratio, 3),
            'vocabulary_sophistication': round(vocabulary_sophistication, 3),
            'avg_sentence_length': round(avg_sentence_length, 2),
            'complexity_score': round(complexity_score, 2),
            'complexity_level': self._get_complexity_level(complexity_score)
        }
    
    def _analyze_seo_metrics(self, text):
        """Analyze SEO-related metrics"""
        words = text.split()
        sentences = self._split_sentences(text)
        
        # Keyword density (top 5 words)
        word_freq = Counter(word.lower() for word in words if len(word) > 3)
        top_words = word_freq.most_common(5)
        
        keyword_density = {}
        for word, freq in top_words:
            density = (freq / len(words)) * 100
            keyword_density[word] = round(density, 2)
        
        # Content structure
        headings = len(re.findall(r'^#+\s', text, re.MULTILINE))  # Markdown headings
        
        return {
            'keyword_density': keyword_density,
            'content_length': len(words),
            'headings_count': headings,
            'readability_seo_score': min(100, max(0, 100 - abs(len(words) - 300) / 10)),  # Optimal ~300 words
            'seo_recommendations': self._get_seo_recommendations(len(words), keyword_density)
        }
    
    def _calculate_reading_time(self, text):
        """Calculate estimated reading time"""
        words = len(text.split())
        # Average reading speed: 200-250 words per minute
        reading_time_minutes = words / 225
        return {
            'minutes': round(reading_time_minutes, 1),
            'seconds': round(reading_time_minutes * 60, 0),
            'words_per_minute': 225
        }
    
    def _calculate_quality_score(self, readability, sentiment, complexity):
        """Calculate overall content quality score"""
        readability_score = readability.get('flesch_score', 50)
        sentiment_confidence = sentiment.get('confidence', 0.5)
        complexity_score = complexity.get('complexity_score', 50)
        
        # Weighted quality score
        quality = (readability_score * 0.4) + (sentiment_confidence * 100 * 0.3) + (min(complexity_score, 80) * 0.3)
        
        return {
            'overall_score': round(quality, 2),
            'grade': self._get_quality_grade(quality),
            'recommendations': self._get_quality_recommendations(readability_score, sentiment_confidence, complexity_score)
        }
    
    # Helper methods for categorization
    def _get_difficulty_level(self, flesch_score):
        if flesch_score >= 90: return "Very Easy"
        elif flesch_score >= 80: return "Easy"
        elif flesch_score >= 70: return "Fairly Easy"
        elif flesch_score >= 60: return "Standard"
        elif flesch_score >= 50: return "Fairly Difficult"
        elif flesch_score >= 30: return "Difficult"
        else: return "Very Difficult"
    
    def _get_grade_level(self, grade):
        if grade <= 6: return "Elementary"
        elif grade <= 8: return "Middle School"
        elif grade <= 12: return "High School"
        elif grade <= 16: return "College"
        else: return "Graduate"
    
    def _get_emotional_tone(self, polarity, subjectivity):
        if subjectivity < 0.3:
            return "Objective"
        elif polarity > 0.3:
            return "Enthusiastic"
        elif polarity < -0.3:
            return "Critical"
        else:
            return "Balanced"
    
    def _get_complexity_level(self, score):
        if score < 30: return "Simple"
        elif score < 50: return "Moderate"
        elif score < 70: return "Complex"
        else: return "Very Complex"
    
    def _get_quality_grade(self, score):
        if score >= 90: return "A+"
        elif score >= 80: return "A"
        elif score >= 70: return "B"
        elif score >= 60: return "C"
        else: return "Needs Improvement"
    
    def _get_seo_recommendations(self, word_count, keyword_density):
        recommendations = []
        
        if word_count < 300:
            recommendations.append("Consider adding more content (aim for 300+ words)")
        elif word_count > 2000:
            recommendations.append("Content might be too long for web reading")
        
        if not keyword_density:
            recommendations.append("Add relevant keywords for better SEO")
        
        return recommendations
    
    def _get_quality_recommendations(self, readability, sentiment_conf, complexity):
        recommendations = []
        
        if readability < 60:
            recommendations.append("Improve readability with shorter sentences")
        if sentiment_conf < 0.5:
            recommendations.append("Consider more definitive language")
        if complexity > 80:
            recommendations.append("Simplify complex concepts for broader audience")
        
        return recommendations

class AdvancedAIAssistant:
    """Enhanced AI Assistant with advanced capabilities"""
    
    def __init__(self):
        self.conversation_history = []
        self.context_memory = {}
        self.personality_modes = {
            'professional': 'formal and business-oriented',
            'academic': 'scholarly and research-focused',
            'creative': 'imaginative and artistic',
            'technical': 'precise and engineering-focused'
        }
    
    def generate_advanced_response(self, prompt, context=None, personality='professional'):
        """Generate advanced AI response with context awareness"""
        
        # Analyze prompt intent
        intent = self._analyze_intent(prompt)
        
        # Generate contextual response
        response = self._generate_contextual_response(prompt, intent, context, personality)
        
        # Add to conversation history
        self.conversation_history.append({
            'prompt': prompt,
            'response': response,
            'intent': intent,
            'timestamp': datetime.now(),
            'personality': personality
        })
        
        return {
            'response': response,
            'intent': intent,
            'confidence': self._calculate_response_confidence(prompt, response),
            'suggestions': self._generate_follow_up_suggestions(intent),
            'personality_used': personality
        }
    
    def _analyze_intent(self, prompt):
        """Analyze user intent from prompt"""
        prompt_lower = prompt.lower()
        
        intents = {
            'document_analysis': ['analyze', 'analysis', 'document', 'text', 'readability', 'sentiment'],
            'code_help': ['code', 'programming', 'python', 'javascript', 'function', 'debug'],
            'research': ['research', 'study', 'academic', 'paper', 'citation', 'methodology'],
            'creative': ['creative', 'story', 'poem', 'design', 'art', 'brainstorm'],
            'technical': ['technical', 'engineering', 'system', 'architecture', 'database'],
            'business': ['business', 'strategy', 'market', 'analysis', 'report', 'presentation'],
            'general': ['help', 'what', 'how', 'why', 'explain', 'tell me']
        }
        
        for intent, keywords in intents.items():
            if any(keyword in prompt_lower for keyword in keywords):
                return intent
        
        return 'general'
    
    def _generate_contextual_response(self, prompt, intent, context, personality):
        """Generate response based on intent and context"""
        
        responses = {
            'document_analysis': self._generate_analysis_response(prompt, context),
            'code_help': self._generate_code_response(prompt, context),
            'research': self._generate_research_response(prompt, context),
            'creative': self._generate_creative_response(prompt, context),
            'technical': self._generate_technical_response(prompt, context),
            'business': self._generate_business_response(prompt, context),
            'general': self._generate_general_response(prompt, context)
        }
        
        base_response = responses.get(intent, self._generate_general_response(prompt, context))
        
        # Adjust for personality
        return self._adjust_for_personality(base_response, personality)
    
    def _generate_analysis_response(self, prompt, context):
        return """📊 **Advanced Document Analysis Assistant**

I can perform comprehensive document analysis including:

🔍 **Deep Analysis Features:**
- Multi-dimensional readability scoring (Flesch, SMOG, etc.)
- Advanced sentiment analysis with confidence metrics
- Topic modeling and keyword extraction
- Writing style and complexity assessment
- SEO optimization recommendations

📈 **Professional Insights:**
- Quality scoring and grading
- Audience targeting recommendations  
- Content optimization suggestions
- Comparative analysis capabilities

Would you like me to analyze a specific document or explain any of these features in detail?"""
    
    def _generate_code_response(self, prompt, context):
        return """💻 **Advanced Programming Assistant**

I can help with comprehensive coding tasks:

🛠️ **Development Support:**
```python
# Example: Advanced text analysis function
def advanced_analysis(text, options={}):
    analyzer = DocumentAnalyzer()
    return analyzer.comprehensive_analysis(
        text, 
        language=options.get('language', 'english'),
        include_seo=options.get('seo', True)
    )
```

🚀 **Capabilities:**
- Code generation and optimization
- Debugging and error resolution
- Architecture and design patterns
- Performance optimization
- Testing strategies

What specific programming challenge can I help you solve?"""
    
    def _generate_research_response(self, prompt, context):
        return """🎓 **Advanced Research Assistant**

I provide comprehensive research support:

📚 **Research Capabilities:**
- Literature review methodology
- Data analysis and interpretation
- Statistical analysis guidance
- Citation and referencing
- Research design consultation

📊 **Analysis Tools:**
- Quantitative and qualitative methods
- Survey design and analysis
- Hypothesis testing frameworks
- Publication preparation
- Academic writing enhancement

🔬 **Specialized Areas:**
- Scientific research methods
- Social science methodologies
- Business research approaches
- Technical documentation

What research project are you working on?"""
    
    def _generate_creative_response(self, prompt, context):
        return """🎨 **Creative AI Assistant**

I can help unleash your creativity:

✨ **Creative Services:**
- Story and content creation
- Brainstorming and ideation
- Creative writing techniques
- Design concept development
- Artistic project planning

🌟 **Inspiration Tools:**
- Creative prompts and exercises
- Style and tone development
- Character and plot creation
- Visual concept descriptions
- Marketing copy creation

🎭 **Collaborative Creation:**
- Interactive storytelling
- Creative problem solving
- Artistic feedback and refinement
- Multi-media project planning

What creative project shall we explore together?"""
    
    def _generate_technical_response(self, prompt, context):
        return """⚙️ **Technical Engineering Assistant**

I provide advanced technical support:

🔧 **Engineering Expertise:**
- System architecture design
- Technical documentation
- Performance optimization
- Security analysis and recommendations
- Integration planning

📐 **Technical Analysis:**
- Requirements analysis
- Technical feasibility studies
- Risk assessment and mitigation
- Quality assurance strategies
- Scalability planning

🛡️ **Specialized Areas:**
- Database design and optimization
- API development and integration
- Cloud architecture and deployment
- DevOps and automation
- Security best practices

What technical challenge are you facing?"""
    
    def _generate_business_response(self, prompt, context):
        return """💼 **Business Strategy Assistant**

I offer comprehensive business support:

📈 **Strategic Analysis:**
- Market research and analysis
- Competitive intelligence
- Business model development
- Financial planning and analysis
- Risk assessment and management

📊 **Business Intelligence:**
- Data-driven decision making
- Performance metrics and KPIs
- Process optimization
- Stakeholder analysis
- Growth strategy development

🎯 **Professional Services:**
- Presentation development
- Report writing and analysis
- Project management support
- Team collaboration strategies
- Change management guidance

How can I help advance your business objectives?"""
    
    def _generate_general_response(self, prompt, context):
        return f"""🤖 **SmartDoc AI Pro Assistant**

I'm here to provide comprehensive assistance across multiple domains:

🎯 **Core Capabilities:**
- Advanced document analysis and insights
- Professional writing and editing support
- Technical problem solving and coding
- Research and academic assistance
- Creative project development
- Business strategy and analysis

💡 **Smart Features:**
- Context-aware responses
- Multi-language support
- Real-time analysis and feedback
- Personalized recommendations
- Integration with professional tools

🚀 **Getting Started:**
You asked: "{prompt}"

I can help you with this and much more. Would you like me to:
1. Provide more specific guidance on your query
2. Suggest related tools and features
3. Offer step-by-step assistance

How would you like to proceed?"""
    
    def _adjust_for_personality(self, response, personality):
        """Adjust response tone based on personality mode"""
        if personality == 'academic':
            return f"**Academic Mode:** {response}\n\n*Note: Response optimized for scholarly and research contexts.*"
        elif personality == 'creative':
            return f"**Creative Mode:** {response}\n\n*✨ Embracing imagination and innovative thinking!*"
        elif personality == 'technical':
            return f"**Technical Mode:** {response}\n\n*⚙️ Precision-focused technical assistance.*"
        else:  # professional
            return f"**Professional Mode:** {response}\n\n*🎯 Business-oriented professional assistance.*"
    
    def _calculate_response_confidence(self, prompt, response):
        """Calculate confidence score for response"""
        # Simple confidence calculation based on response length and prompt matching
        confidence = min(1.0, len(response) / 500)  # Longer responses = higher confidence
        return round(confidence, 3)
    
    def _generate_follow_up_suggestions(self, intent):
        """Generate contextual follow-up suggestions"""
        suggestions = {
            'document_analysis': [
                "Upload a document for comprehensive analysis",
                "Compare multiple documents",
                "Generate detailed readability report",
                "Analyze sentiment trends over time"
            ],
            'code_help': [
                "Review code for optimization opportunities",
                "Generate unit tests for functions",
                "Explain complex algorithms",
                "Debug specific error messages"
            ],
            'research': [
                "Design research methodology",
                "Analyze survey data",
                "Format citations properly",
                "Create literature review outline"
            ],
            'general': [
                "Explore document analysis features",
                "Try the AI chat capabilities",
                "Generate sample data for testing",
                "Learn about advanced tools"
            ]
        }
        
        return suggestions.get(intent, suggestions['general'])

class AdvancedDataExporter:
    """Enhanced data export with multiple formats and advanced features"""
    
    @staticmethod
    def export_comprehensive_report(analysis_data, format_type='json'):
        """Export comprehensive analysis report"""
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"smartdoc_comprehensive_report_{timestamp}"
        
        if format_type.lower() == 'json':
            content = json.dumps(analysis_data, indent=2, default=str)
            return content, f"{filename}.json", "application/json"
        
        elif format_type.lower() == 'csv':
            # Flatten data for CSV export
            flattened_data = AdvancedDataExporter._flatten_analysis_data(analysis_data)
            csv_content = AdvancedDataExporter._dict_to_csv(flattened_data)
            return csv_content, f"{filename}.csv", "text/csv"
        
        elif format_type.lower() == 'html':
            html_content = AdvancedDataExporter._generate_html_report(analysis_data)
            return html_content, f"{filename}.html", "text/html"
        
        else:
            return None, None, None
    
    @staticmethod
    def _flatten_analysis_data(data):
        """Flatten nested analysis data for tabular export"""
        flattened = []
        
        if isinstance(data, list):
            for item in data:
                if isinstance(item, dict):
                    flat_item = {}
                    for key, value in item.items():
                        if isinstance(value, dict):
                            for sub_key, sub_value in value.items():
                                flat_item[f"{key}_{sub_key}"] = sub_value
                        else:
                            flat_item[key] = value
                    flattened.append(flat_item)
        
        return flattened
    
    @staticmethod
    def _dict_to_csv(data):
        """Convert dictionary data to CSV format"""
        if not data:
            return ""
        
        headers = list(data[0].keys())
        csv_lines = [','.join(headers)]
        
        for row in data:
            csv_lines.append(','.join(str(row.get(header, '')) for header in headers))
        
        return '\n'.join(csv_lines)
    
    @staticmethod
    def _generate_html_report(data):
        """Generate HTML report from analysis data"""
        html_template = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>SmartDoc AI Pro - Comprehensive Report</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; }
                .header { background: linear-gradient(135deg, #667eea, #764ba2); color: white; padding: 20px; border-radius: 10px; }
                .section { margin: 20px 0; padding: 15px; border-left: 4px solid #667eea; background: #f8f9fa; }
                .metric { display: inline-block; margin: 10px; padding: 10px; background: white; border-radius: 5px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
                table { width: 100%; border-collapse: collapse; margin: 10px 0; }
                th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
                th { background-color: #667eea; color: white; }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>📊 SmartDoc AI Pro - Analysis Report</h1>
                <p>Generated on: {timestamp}</p>
            </div>
            
            <div class="section">
                <h2>📈 Analysis Summary</h2>
                <p>Comprehensive document analysis results with advanced metrics and insights.</p>
            </div>
            
            <div class="section">
                <h2>📊 Data Export</h2>
                <p>This report contains detailed analysis data in structured format.</p>
                <pre>{data_json}</pre>
            </div>
        </body>
        </html>
        """.format(
            timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            data_json=json.dumps(data, indent=2, default=str)
        )
        
        return html_template

class AdvancedDatabaseManager:
    """Advanced database operations for SmartDoc AI Pro"""
    
    def __init__(self, db_path='smartdoc_advanced.db'):
        self.db_path = db_path
        self.init_advanced_tables()
    
    def init_advanced_tables(self):
        """Initialize advanced database schema"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        # Enhanced documents table
        c.execute('''CREATE TABLE IF NOT EXISTS documents_advanced
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      title TEXT NOT NULL,
                      content TEXT NOT NULL,
                      analysis_data TEXT,
                      metadata TEXT,
                      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                      updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                      user_id TEXT,
                      document_hash TEXT UNIQUE,
                      file_type TEXT,
                      file_size INTEGER,
                      language TEXT DEFAULT 'english',
                      quality_score REAL,
                      readability_score REAL,
                      sentiment_score REAL)''')
        
        # Advanced analytics table
        c.execute('''CREATE TABLE IF NOT EXISTS analytics_advanced
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      document_id INTEGER,
                      metric_name TEXT NOT NULL,
                      metric_value REAL,
                      metric_metadata TEXT,
                      timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                      analysis_version TEXT,
                      FOREIGN KEY (document_id) REFERENCES documents_advanced (id))''')
        
        # User sessions and preferences
        c.execute('''CREATE TABLE IF NOT EXISTS user_sessions_advanced
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      session_id TEXT UNIQUE NOT NULL,
                      user_data TEXT,
                      preferences TEXT,
                      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                      last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                      session_duration INTEGER DEFAULT 0)''')
        
        # Search history
        c.execute('''CREATE TABLE IF NOT EXISTS search_history
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      user_id TEXT,
                      search_query TEXT NOT NULL,
                      search_type TEXT,
                      results_count INTEGER,
                      timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
        
        conn.commit()
        conn.close()
    
    def save_advanced_analysis(self, document_data, analysis_results):
        """Save comprehensive analysis results"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        try:
            # Generate document hash for deduplication
            content_hash = hashlib.md5(document_data['content'].encode()).hexdigest()
            
            # Insert or update document
            c.execute('''INSERT OR REPLACE INTO documents_advanced
                         (title, content, analysis_data, metadata, document_hash, 
                          file_type, quality_score, readability_score, sentiment_score)
                         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                      (document_data.get('title', 'Untitled'),
                       document_data['content'],
                       json.dumps(analysis_results, default=str),
                       json.dumps(document_data.get('metadata', {}), default=str),
                       content_hash,
                       document_data.get('file_type', 'text'),
                       analysis_results.get('quality_score', {}).get('overall_score', 0),
                       analysis_results.get('readability', {}).get('flesch_score', 0),
                       analysis_results.get('sentiment', {}).get('polarity', 0)))
            
            document_id = c.lastrowid
            
            # Save detailed metrics
            self._save_detailed_metrics(c, document_id, analysis_results)
            
            conn.commit()
            return document_id
            
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def _save_detailed_metrics(self, cursor, document_id, analysis_results):
        """Save detailed analysis metrics"""
        metrics_to_save = [
            ('word_count', analysis_results.get('basic_metrics', {}).get('word_count', 0)),
            ('sentence_count', analysis_results.get('basic_metrics', {}).get('sentence_count', 0)),
            ('readability_flesch', analysis_results.get('readability', {}).get('flesch_score', 0)),
            ('sentiment_polarity', analysis_results.get('sentiment', {}).get('polarity', 0)),
            ('complexity_score', analysis_results.get('complexity', {}).get('complexity_score', 0)),
            ('quality_overall', analysis_results.get('quality_score', {}).get('overall_score', 0))
        ]
        
        for metric_name, metric_value in metrics_to_save:
            cursor.execute('''INSERT INTO analytics_advanced
                             (document_id, metric_name, metric_value, analysis_version)
                             VALUES (?, ?, ?, ?)''',
                          (document_id, metric_name, metric_value, '2.0'))
    
    def get_analysis_history(self, limit=50):
        """Retrieve analysis history with advanced filtering"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        c.execute('''SELECT id, title, created_at, quality_score, 
                            readability_score, sentiment_score, file_type
                     FROM documents_advanced 
                     ORDER BY created_at DESC 
                     LIMIT ?''', (limit,))
        
        results = c.fetchall()
        conn.close()
        
        return [
            {
                'id': row[0],
                'title': row[1],
                'created_at': row[2],
                'quality_score': row[3],
                'readability_score': row[4],
                'sentiment_score': row[5],
                'file_type': row[6]
            }
            for row in results
        ]
    
    def search_documents(self, query, search_type='content'):
        """Advanced document search with full-text capabilities"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        if search_type == 'content':
            c.execute('''SELECT id, title, content, quality_score, created_at
                         FROM documents_advanced 
                         WHERE content LIKE ? OR title LIKE ?
                         ORDER BY quality_score DESC''', 
                      (f'%{query}%', f'%{query}%'))
        else:
            c.execute('''SELECT id, title, content, quality_score, created_at
                         FROM documents_advanced 
                         WHERE title LIKE ?
                         ORDER BY created_at DESC''', 
                      (f'%{query}%',))
        
        results = c.fetchall()
        conn.close()
        
        return [
            {
                'id': row[0],
                'title': row[1],
                'content': row[2][:200] + '...' if len(row[2]) > 200 else row[2],
                'quality_score': row[3],
                'created_at': row[4]
            }
            for row in results
        ]