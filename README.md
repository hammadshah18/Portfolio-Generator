# AI Portfolio Maker

An AI-powered web application that generates modern, professional portfolio websites using Google's Gemini API. Simply describe what you want, and let AI create a stunning portfolio for you.

## Features

- **AI-Powered Generation**: Uses Google Gemini 2.5 Flash to create custom portfolio websites
- **Real-time Preview**: Live preview of generated portfolios
- **Instant Download**: Download your portfolio as a ZIP file ready to deploy
- **Easy Editing**: Modify your portfolio with natural language instructions
- **Modern Design**: Generates sleek, 2025-standard portfolio websites with:
  - Responsive design for all devices
  - Smooth animations and transitions
  - Modern UI components and layouts
  - Multiple design themes (dark, minimal, professional, creative, etc.)
- **Pure Frontend**: Generates only HTML, CSS, and JavaScript - no backend dependencies

## Tech Stack

- **Backend**: FastAPI
- **AI/LLM**: Google Gemini 2.5 Flash (via LangChain)
- **Frontend Generation**: HTML, CSS, JavaScript
- **Environment**: Python 3.x

## Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.8 or higher
- pip (Python package manager)
- Google API Key for Gemini

## Installation

1. **Clone or download this project**
   ```bash
   cd Portfolio_maker
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install fastapi uvicorn python-dotenv langchain langchain-google-genai pydantic
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root:
   ```
   GOOGLE_API_KEY=your_google_api_key_here
   ```
   
   Get your Google API Key from: https://makersuite.google.com/app/apikey

5. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```

   The API will be available at `http://localhost:8000`

## Usage

### API Endpoints

#### 1. **Generate Portfolio** (POST)
   Create a new portfolio based on a text description.
   
   ```
   POST /generate
   ```
   
   **Request Body:**
   ```json
   {
     "prompt": "Create a modern portfolio for a full-stack developer with Python and React skills. Include a dark theme with blue accents."
   }
   ```
   
   **Response:**
   ```json
   {
     "session_id": "uuid-here",
     "preview_url": "/preview/uuid-here",
     "download_zip": "/download/uuid-here"
   }
   ```

#### 2. **Preview Portfolio** (GET)
   View the generated portfolio in your browser.
   
   ```
   GET /preview/{session_id}
   ```

#### 3. **Download Portfolio** (GET)
   Download the portfolio as a ZIP file.
   
   ```
   GET /download/{session_id}
   ```

#### 4. **Edit Portfolio** (POST)
   Modify an existing portfolio with natural language instructions.
   
   ```
   POST /edit
   ```
   
   **Request Body:**
   ```json
   {
     "session_id": "uuid-here",
     "instruction": "Change the theme to a minimalist design with light colors. Add more spacing between sections."
   }
   ```
   
   **Response:**
   ```json
   {
     "message": "Portfolio updated",
     "preview_url": "/preview/uuid-here",
     "download_zip": "/download/uuid-here"
   }
   ```

#### 5. **Health Check** (GET)
   Check if the API is running.
   
   ```
   GET /
   ```

## Project Structure

```
Portfolio_maker/
├── main.py              # Main FastAPI application
├── README.md            # This file
├── .env                 # Environment variables (create this)
├── .gitignore           # Git ignore file
└── portfolio_*/         # Generated portfolio folders (created at runtime)
    ├── index.html
    ├── style.css
    └── script.js
```

## Example Prompts

Here are some example prompts you can use to generate portfolios:

- "Create a portfolio for a data scientist with expertise in machine learning and Python. Use a dark theme with neon accents."
- "Build a creative portfolio for a UI/UX designer. Include project showcase, testimonials, and contact form. Use pastel colors."
- "Generate a professional portfolio for a software engineer. Include experience, skills, and blog section. Keep it minimal and clean."
- "Make a portfolio for a freelance photographer. Showcase projects with image galleries. Use a modern gradient design."

## Deployment

To deploy this application:

1. Install production server: `pip install gunicorn`
2. Run: `gunicorn -w 4 -b 0.0.0.0:8000 main:app`
3. Deploy to platforms like:
   - Heroku
   - Railway
   - Render
   - PythonAnywhere
   - AWS/Azure App Service

## Important Notes

- All generated portfolios are **pure frontend** - they work as static websites
- Each portfolio session is stored in memory and as files on disk
- Downloaded ZIP files can be deployed directly to any web hosting service
- The Gemini API enforces rate limits; monitor your API usage

## Troubleshooting

### "Session not found" error
- The session ID may have expired or be incorrect
- Generate a new portfolio

### Blank or incomplete portfolio
- Check your Google API key is valid
- Verify your internet connection
- Try regenerating with a different prompt

### API won't start
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check that port 8000 is not in use
- Verify Python version is 3.8+

## Contributing

Feel free to fork, modify, and improve this project. Contributions are welcome!

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review your Gemini API key configuration
3. Ensure all dependencies are correctly installed

## Future Enhancements

- Database support for persistent sessions
- User authentication and saved portfolios
- Template variety and customization options
- Analytics and visitor tracking
- More export formats (PDF, etc.)
- Batch generation capabilities

---

Made with ❤️ using FastAPI and Google Gemini AI
