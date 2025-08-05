from flask import Flask, request, jsonify, render_template
import os
from datetime import datetime
import json
import requests
from typing import List, Dict, Any
from pydantic import BaseModel, ValidationError
import logfire
from dotenv import load_dotenv
import random

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configuration
API_KEY = os.getenv('API_KEY')
BASE_URL = os.getenv('BASE_URL')
MODEL_NAME = os.getenv('MODEL_NAME')
LOGFIRE_TOKEN = os.getenv('LOGFIRE_TOKEN')

# Initialize Logfire with proper keyword argument
logfire.configure(token=LOGFIRE_TOKEN)
logfire.info('Hello, {place}!', place='World')


# Pydantic Models
class TrendingNewsRequest(BaseModel):
    topic: str

class FactCheckRequest(BaseModel):
    claim: str

class SummarizeRequest(BaseModel):
    article_text: str

class AgentResponse(BaseModel):
    agent: str
    status: str
    data: Any
    timestamp: str

# Mock Data for Demonstration
MOCK_NEWS_DATA = {
    "ai": [
        "OpenAI announces GPT-5 breakthrough in multimodal reasoning",
        "Google DeepMind's Gemini 2.0 outperforms human experts in scientific research",
        "Meta's new AI assistant integrates with Reality Labs VR platform",
        "Microsoft Copilot gets major upgrade with real-time web search",
        "Anthropic's Claude 4 shows significant improvements in code generation"
    ],
    "tech": [
        "Apple unveils revolutionary M4 Ultra chip with 40-core GPU",
        "Tesla's Full Self-Driving beta expands to European markets",
        "Microsoft acquires cybersecurity startup for $2.1 billion",
        "Amazon Web Services launches quantum computing cloud platform",
        "Meta's Reality Labs reports breakthrough in AR glasses technology"
    ],
    "politics": [
        "Senate passes bipartisan infrastructure bill with AI regulation framework",
        "European Union proposes new AI governance standards",
        "Presidential candidate announces AI-first policy platform",
        "Congress debates regulation of social media algorithms",
        "International AI safety summit concludes with landmark agreement"
    ],
    "finance": [
        "Bitcoin reaches new all-time high of $98,000",
        "Major banks announce blockchain payment integration",
        "AI trading algorithms show 40% better performance than human traders",
        "Federal Reserve considers digital dollar pilot program",
        "Tech stocks surge following AI earnings reports"
    ]
}

MOCK_RAG_DATA = {
    "openai apple partnership": {
        "sources": [
            "TechCrunch: OpenAI and Apple in talks for potential integration",
            "Reuters: Apple considers AI partnership amid competitive pressure",
            "Bloomberg: No official confirmation of OpenAI-Apple deal"
        ],
        "verification": "UNCONFIRMED",
        "summary": "Multiple sources report ongoing discussions between OpenAI and Apple regarding potential AI integration, but no official partnership has been announced."
    },
    "meta llm release": {
        "sources": [
            "Meta AI Blog: Introducing Llama 3.1 with enhanced capabilities",
            "VentureBeat: Meta's new language model shows significant improvements",
            "The Verge: Meta releases open-source AI model to compete with GPT-4"
        ],
        "verification": "CONFIRMED",
        "summary": "Meta has officially released Llama 3.1, an improved language model with enhanced reasoning capabilities and broader multilingual support."
    }
}

class NewsAgent:
    def __init__(self, name: str):
        self.name = name
    
    def log_activity(self, action: str, data: Dict):
        logfire.info(f"{self.name} Agent Activity", 
                    agent=self.name, 
                    action=action, 
                    data=data,
                    timestamp=datetime.now().isoformat())

class ConversationAgent(NewsAgent):
    def __init__(self):
        super().__init__("Conversation")
        self.trending_agent = TrendingNewsAgent()
        self.fact_checker = FactCheckerAgent()
        self.summarizer = NewsSummarizerAgent()
    
    def route_request(self, intent: str, data: Dict) -> AgentResponse:
        self.log_activity("route_request", {"intent": intent, "data": data})
        
        try:
            if intent == "trending":
                result = self.trending_agent.get_trending_news(data.get("topic", "general"))
            elif intent == "fact_check":
                result = self.fact_checker.fact_check_claim(data.get("claim", ""))
            elif intent == "summarize":
                result = self.summarizer.summarize_news(data.get("article_text", ""))
            else:
                raise ValueError(f"Unknown intent: {intent}")
            
            return AgentResponse(
                agent=self.name,
                status="success",
                data=result,
                timestamp=datetime.now().isoformat()
            )
        except Exception as e:
            self.log_activity("error", {"error": str(e)})
            return AgentResponse(
                agent=self.name,
                status="error",
                data={"error": str(e)},
                timestamp=datetime.now().isoformat()
            )

class TrendingNewsAgent(NewsAgent):
    def __init__(self):
        super().__init__("TrendingNews")
    
    def get_trending_news(self, topic: str) -> List[str]:
        self.log_activity("get_trending_news", {"topic": topic})
        
        # Simulate web search with mock data
        topic_lower = topic.lower()
        if topic_lower in MOCK_NEWS_DATA:
            headlines = random.sample(MOCK_NEWS_DATA[topic_lower], min(5, len(MOCK_NEWS_DATA[topic_lower])))
        else:
            # Default to AI news if topic not found
            headlines = random.sample(MOCK_NEWS_DATA["ai"], 3)
        
        return headlines

class FactCheckerAgent(NewsAgent):
    def __init__(self):
        super().__init__("FactChecker")
    
    def fact_check_claim(self, claim: str) -> Dict[str, Any]:
        self.log_activity("fact_check_claim", {"claim": claim})
        
        # Simulate RAG lookup
        claim_lower = claim.lower()
        
        # Simple keyword matching for demo
        for key, value in MOCK_RAG_DATA.items():
            if any(keyword in claim_lower for keyword in key.split()):
                return value
        
        # Default response for unknown claims
        return {
            "sources": ["No specific sources found"],
            "verification": "INSUFFICIENT_DATA",
            "summary": f"Could not find sufficient reliable sources to verify the claim: '{claim}'"
        }

class NewsSummarizerAgent(NewsAgent):
    def __init__(self):
        super().__init__("NewsSummarizer")
    
    def summarize_news(self, article_text: str) -> List[str]:
        self.log_activity("summarize_news", {"text_length": len(article_text)})
        
        # Simple summarization (in production, would use AI API)
        if len(article_text) < 100:
            return ["Article too short to summarize effectively."]
        
        # Mock summary points
        summary_points = [
            "Key development in the reported topic shows significant impact",
            "Multiple stakeholders are involved in the ongoing situation",
            "Expert analysis suggests potential future implications",
            "The matter requires continued monitoring and assessment"
        ]
        
        return summary_points[:3]  # Return first 3 points

# Initialize conversation agent
conversation_agent = ConversationAgent()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/trending', methods=['POST'])
def get_trending():
    try:
        data = request.get_json()
        trending_request = TrendingNewsRequest(**data)
        
        result = conversation_agent.route_request("trending", {"topic": trending_request.topic})
        return jsonify(result.dict())
    
    except ValidationError as e:
        return jsonify({"error": "Invalid request", "details": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/fact-check', methods=['POST'])
def fact_check():
    try:
        data = request.get_json()
        fact_check_request = FactCheckRequest(**data)
        
        result = conversation_agent.route_request("fact_check", {"claim": fact_check_request.claim})
        return jsonify(result.dict())
    
    except ValidationError as e:
        return jsonify({"error": "Invalid request", "details": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/summarize', methods=['POST'])
def summarize():
    try:
        data = request.get_json()
        summarize_request = SummarizeRequest(**data)
        
        result = conversation_agent.route_request("summarize", {"article_text": summarize_request.article_text})
        return jsonify(result.dict())
    
    except ValidationError as e:
        return jsonify({"error": "Invalid request", "details": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy",
        "agents": ["Conversation", "TrendingNews", "FactChecker", "NewsSummarizer"],
        "timestamp": datetime.now().isoformat()
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)