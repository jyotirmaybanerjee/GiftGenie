# GiftGenie AI Agent 🎁

An intelligent AI-powered gift recommendation service that helps users find the perfect gifts for any occasion. Built with FastAPI, LangChain, and Google Gemini AI.

## Features

- 🤖 **AI-Powered Recommendations**: Uses Google Gemini AI to generate personalized gift suggestions
- 🎯 **Occasion-Based Greetings**: Adapts tone and suggestions based on the occasion (Christmas, Birthday, Wedding, etc.)
- 💬 **Interactive Chat Interface**: Web-based chat interface for natural conversation
- 🧠 **Memory Management**: Maintains conversation context using LangChain memory
- 📧 **Email Integration**: Send curated gift lists via email
- 🔧 **RESTful API**: Complete API for integration with other applications
- 🎨 **Modern UI**: Beautiful, responsive web interface

## Quick Start

### Prerequisites

- Python 3.8 or higher
- Google API key for Gemini AI

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd GiftGenie-ai-agent
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp env.example .env
   ```
   
   Edit `.env` and add your Google API key:
   ```
   GOOGLE_API_KEY=your_google_api_key_here
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8000` to access the web interface.

## Getting a Google API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key and add it to your `.env` file

## Usage

### Web Interface

1. Open `http://localhost:8000` in your browser
2. Start chatting with the AI agent
3. Provide details about the recipient and occasion
4. Get personalized gift recommendations
5. Request to email the suggestions

### API Endpoints

#### Chat with the Agent
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "I need a gift for my 25-year-old sister\'s birthday, budget $50"}'
```

#### Get Gift Recommendations
```bash
curl -X POST "http://localhost:8000/recommend" \
  -H "Content-Type: application/json" \
  -d '{
    "recipient_age": 25,
    "occasion": "birthday",
    "price_range": "$30-50",
    "gender": "female",
    "interests": "art, books, coffee"
  }'
```

#### Health Check
```bash
curl "http://localhost:8000/health"
```

### Example Conversation

**User**: "I need a gift for my mom's 50th birthday"

**GiftGenie**: "🎉 Happy Birthday! Let's make her special day even brighter. To find the perfect gift, I'd love to know:
- What's your budget range?
- Does she have any hobbies or interests?
- Any specific preferences (practical, sentimental, etc.)?"

**User**: "Budget around $100, she loves gardening and cooking"

**GiftGenie**: "Perfect! Here are some thoughtful gift ideas for your mom:

1. **Premium Herb Garden Kit** - Complete with organic seeds, ceramic pots, and gardening tools (~$45)
2. **Professional Chef Knife Set** - High-quality knives perfect for her cooking passion (~$85)
3. **Indoor Herb Growing Station** - LED grow lights with timer for year-round herbs (~$75)
4. **Personalized Recipe Book** - Custom cookbook with family recipes and photos (~$60)
5. **Garden-to-Table Cookbook Collection** - Beautiful hardcover books (~$40)

Would you like me to refine any of these suggestions or email this list to you?"

## Project Structure

```
GiftGenie-ai-agent/
├── main.py                 # FastAPI application
├── giftgenie_agent.py      # Core AI agent implementation
├── requirements.txt        # Python dependencies
├── env.example            # Environment variables template
└── README.md              # This file
```

## Configuration

### Environment Variables

- `GOOGLE_API_KEY`: Your Google Gemini API key (required)
- `EMAIL_HOST`: SMTP server for email functionality (optional)
- `EMAIL_PORT`: SMTP port (optional)
- `EMAIL_USERNAME`: Email username (optional)
- `EMAIL_PASSWORD`: Email password (optional)
- `DEBUG`: Enable debug mode (default: True)
- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)

## API Documentation

Once the server is running, visit `http://localhost:8000/docs` for interactive API documentation powered by Swagger UI.

## Development

### Running in Development Mode

```bash
# Install development dependencies
pip install -r requirements.txt

# Run with auto-reload
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Testing

```bash
# Test the health endpoint
curl http://localhost:8000/health

# Test chat functionality
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!"}'
```

## Features in Detail

### AI Agent Capabilities

- **Contextual Understanding**: Maintains conversation history and context
- **Occasion Recognition**: Adapts greetings and suggestions based on special occasions
- **Price Range Filtering**: Ensures suggestions fit within specified budgets
- **Personalization**: Considers age, gender, and interests for tailored recommendations
- **Dynamic Refinement**: Allows users to provide feedback and refine suggestions

### Supported Occasions

- 🎅 Christmas
- 💍 Wedding
- 🎉 Birthday
- 🎓 Graduation
- 💖 Anniversary
- 👶 Baby Shower
- 🎁 General/Other

### Gift Categories

The AI can suggest gifts across various categories:
- Personal Care & Beauty
- Home & Kitchen
- Technology & Gadgets
- Books & Media
- Sports & Outdoor
- Fashion & Accessories
- Arts & Crafts
- Food & Beverage

## Troubleshooting

### Common Issues

1. **"GOOGLE_API_KEY environment variable is required"**
   - Make sure you've created a `.env` file with your Google API key
   - Verify the API key is valid and has Gemini API access

2. **"Failed to initialize GiftGenie agent"**
   - Check your internet connection
   - Verify your Google API key is correct
   - Ensure you have the required dependencies installed

3. **Import errors**
   - Run `pip install -r requirements.txt` to install all dependencies
   - Make sure you're using Python 3.8 or higher

### Getting Help

If you encounter issues:
1. Check the console logs for error messages
2. Verify your environment variables are set correctly
3. Ensure all dependencies are installed
4. Check your Google API key permissions

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Powered by [LangChain](https://langchain.com/)
- AI capabilities provided by [Google Gemini](https://ai.google.dev/)
