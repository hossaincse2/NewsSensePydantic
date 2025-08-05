# 🧠 NewsSense - AI News Intelligence Agent

NewsSense is a multi-agent AI system that helps users track, verify, and summarize breaking news from across the web. Built with Flask, it features trending topic detection, AI-powered fact-checking using RAG (Retrieval-Augmented Generation), and intelligent news summarization.

## 🚀 Features 

### 🤖 Multi-Agent Architecture
- **Conversation Agent**: Routes user requests to specialized agents
- **Trending News Agent**: Fetches and ranks trending headlines by topic
- **Fact Checker Agent**: Verifies claims using RAG-powered fact-checking
- **News Summarizer Agent**: Converts lengthy articles into digestible bullet points

### 🔧 Technical Stack
- **Backend**: Flask with Pydantic validation
- **Frontend**: HTML5 + Tailwind CSS + jQuery
- **AI Integration**: GitHub AI API (GPT-4.1-nano)
- **Logging**: Logfire for comprehensive agent activity tracking
- **Data Models**: Pydantic for request/response validation

![1.png](assets/img/1.png)
![2.png](assets/img/2.png)
![3.png](assets/img/3.png)
![4.png](assets/img/4.png)

## 📁 Project Structure

```
newssense/
├── .env                 # Environment variables
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── templates/
    └── index.html      # Single-page web interface
```

## 🛠️ Installation & Setup

### 1. Clone or Create Project Directory
```bash
mkdir newssense
cd newssense
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Update the `.env` file with your actual API keys:
```bash
API_KEY=your_github_api_key_here
BASE_URL=https://models.github.ai/inference/v1
MODEL_NAME="openai/gpt-4.1-nano"
LOGFIRE_TOKEN=your_logfire_token_here
```

### 5. Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## 🎯 Usage

### Trending News Agent
1. Select a topic (AI, Technology, Politics, Finance)
2. Click "Get Trending" to fetch latest headlines
3. View ranked headlines with timestamp

### Fact Checker Agent
1. Enter a claim in the text area (e.g., "OpenAI partnered with Apple")
2. Click "Fact Check" to verify using RAG
3. View verification status, summary, and sources

### News Summarizer Agent
1. Paste article text in the text area
2. Click "Summarize" to get key bullet points
3. View structured summary with main takeaways

## 🏗️ Architecture Overview

```
User Request
     ↓
🧠 Conversation Agent (Router)
     ├──> 📈 Trending News Agent ──> get_trending_news()
     ├──> ✅ Fact Checker Agent ───> fact_check_claim() [RAG]
     └──> ✍️ News Summarizer Agent ─> summarize_news()
                    ↓
            All activities logged to Logfire
```

## 🔌 API Endpoints

### GET `/`
- Returns the main web interface

### POST `/api/trending`
```json
{
  "topic": "ai"
}
```

### POST `/api/fact-check`
```json
{
  "claim": "OpenAI partnered with Apple"
}
```

### POST `/api/summarize`
```json
{
  "article_text": "Long article content here..."
}
```

### GET `/api/health`
- Returns system health status

## 🧪 Mock Data & RAG Simulation

The current implementation uses mock data for demonstration:

- **Trending News**: Pre-populated headlines across different categories
- **Fact Checking**: Simulated RAG responses with source verification
- **Summarization**: Template-based key point extraction

## 🔄 Production Enhancements

To make this production-ready, consider:

1. **Real Web Search Integration**
   - Replace mock data with actual news APIs (NewsAPI, Google News)
   - Implement web scraping for real-time headlines

2. **Enhanced RAG System**
   - Vector database integration (Pinecone, Weaviate)
   - Document embedding and semantic search
   - Multi-source fact verification

3. **Advanced AI Integration**
   - Connect to actual GitHub AI API for summarization
   - Implement prompt engineering for better results
   - Add content filtering and safety measures

4. **Scalability**
   - Redis for caching frequent requests
   - Database for storing user sessions and history
   - Rate limiting and API key management

## 📊 Logging & Monitoring

All agent activities are logged using Logfire:
- Request routing decisions
- Agent processing times
- Error tracking and debugging
- User interaction patterns

View logs in the Logfire dashboard to monitor system performance.

## 🚦 System Status

The application includes:
- Health check endpoint for monitoring
- Real-time status indicator in the UI
- Error handling with user-friendly messages
- Loading states for better UX

## 🎨 UI Features

- **Responsive Design**: Works on desktop and mobile
- **Real-time Updates**: Dynamic content loading with jQuery
- **Visual Feedback**: Loading animations and status indicators
- **Modern Interface**: Tailwind CSS with gradient backgrounds
- **Accessibility**: Semantic HTML and proper contrast ratios

## 🔧 Development

### Adding New Agents
1. Create new agent class inheriting from `NewsAgent`
2. Implement required methods with Logfire logging
3. Add routing logic in `ConversationAgent`
4. Create API endpoint in Flask app
5. Update frontend with new UI components

### Extending Functionality
- Add new topic categories
- Implement user authentication
- Add article bookmarking
- Create notification system for breaking news

## 📈 Future Roadmap

- [ ] Real-time news streaming
- [ ] Multi-language support
- [ ] Sentiment analysis integration
- [ ] News trend visualization
- [ ] Email/SMS notifications
- [ ] Mobile app development

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Implement changes with tests
4. Update documentation
5. Submit pull request

## 📄 License

MIT License - feel free to use this project for learning and development.

## 🆘 Support

For issues or questions:
1. Check the health endpoint: `/api/health`
2. Review Logfire logs for debugging
3. Ensure all environment variables are set
4. Verify API key permissions

---

**NewsSense** - Bringing AI-powered intelligence to news consumption! 🚀