import os
import json
import zipfile
import uuid
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

app = FastAPI()
# ============== Cors configuration by (Aitzaz)   ================
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://cerevo-ai.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ================= LLM =================
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key=os.getenv("GOOGLE_API_KEY"))

# ================= Prompt =================
template = """
You are a world-class frontend developer and UI/UX designer.

Your task is to generate a **high-quality modern portfolio website** based on the user request.

The website must look like something built by a professional designer in 2025.

TECHNOLOGY RULES (VERY IMPORTANT):
- Use ONLY HTML, CSS and JavaScript
- Do NOT use React
- Do NOT use Next.js
- Do NOT use Node.js
- Do NOT use Python
- Do NOT use Java
- Do NOT use any backend frameworks
- Everything must work as a **static frontend website**

DESIGN QUALITY REQUIREMENTS:

Create a visually impressive and modern UI that includes when appropriate:

• clean layout and strong visual hierarchy  
• modern typography and spacing  
• smooth animations and transitions  
• hover effects and interactive elements  
• responsive design for mobile and desktop  
• modern UI components (cards, hero sections, skill bars, project grids, contact forms)

If appropriate based on the user request, you may include:

• gradient backgrounds  
• glassmorphism / neumorphism design  
• glowing elements or modern lighting effects  
• animated hero sections  
• scroll animations
• animated skill bars
• interactive project cards
• animated navigation menus
• subtle particle or background effects

THEME HANDLING:

The theme, colors, and style must follow the **user's instructions**.

Examples:
- dark theme
- futuristic theme
- minimal theme
- colorful creative theme
- professional corporate theme
- AI/tech theme

If the user specifies colors, animations, sections, or features, implement them exactly.

If the user does NOT specify design details, create a **modern stylish design by default**.

LAYOUT EXPECTATIONS:

A portfolio website should usually include sections like:

Hero section  
About section  
Skills section  
Projects section  
Contact section  

But adapt the layout if the user requests something different.

CODE STRUCTURE RULES:

- index.html must contain the structure
- style.css must contain all styling
- script.js must contain JavaScript functionality and animations
- Link CSS and JS properly inside the HTML
- Use semantic HTML where possible
- Write clean, readable code

OUTPUT FORMAT (VERY IMPORTANT):

Return ONLY valid JSON in this exact format:

{{
 "index.html": "...",
 "style.css": "...",
 "script.js": "..."
}}

User Request:
{user_prompt}
"""

prompt = PromptTemplate(
    input_variables=["user_prompt"],
    template=template
)

chain = prompt | llm

# ================= Models =================

class PortfolioRequest(BaseModel):
    prompt: str


class EditRequest(BaseModel):
    session_id: str
    instruction: str


# ================= Storage =================
SESSIONS = {}

# ================= Helpers =================

def clean_llm_output(text: str):
    text = text.strip()

    if text.startswith("```"):
        text = text.split("```")[1]

    if text.startswith("json"):
        text = text[4:]

    return text.strip()


def save_files(session_id, data):

    folder = f"portfolio_{session_id}"
    os.makedirs(folder, exist_ok=True)

    with open(f"{folder}/index.html", "w", encoding="utf-8") as f:
        f.write(data["index.html"])

    with open(f"{folder}/style.css", "w", encoding="utf-8") as f:
        f.write(data["style.css"])

    with open(f"{folder}/script.js", "w", encoding="utf-8") as f:
        f.write(data["script.js"])

    return folder


def create_zip(folder):

    zip_path = f"{folder}.zip"

    with zipfile.ZipFile(zip_path, "w") as z:
        for file in os.listdir(folder):
            z.write(os.path.join(folder, file), file)

    return zip_path


# ================= Routes =================

@app.get("/")
def health():
    return {"message": "AI Portfolio Builder Running"}


# ===== Generate Portfolio =====
@app.post("/generate")
def generate_portfolio(data: PortfolioRequest):

    response = chain.invoke({"user_prompt": data.prompt})
    response_text = clean_llm_output(response.content)

    try:
        result = json.loads(response_text)
    except:
        return {"error": "Model output parsing failed"}

    session_id = str(uuid.uuid4())

    folder = save_files(session_id, result)

    SESSIONS[session_id] = {
        "folder": folder,
        "files": result
    }

    return {
        "session_id": session_id,
        "preview_url": f"/preview/{session_id}",
        "download_zip": f"/download/{session_id}"
    }


# ===== Live Preview =====
@app.get("/preview/{session_id}", response_class=HTMLResponse)
def preview_portfolio(session_id: str):

    if session_id not in SESSIONS:
        return "Session not found"

    html = SESSIONS[session_id]["files"]["index.html"]

    return HTMLResponse(content=html)


# ===== Download ZIP =====
@app.get("/download/{session_id}")
def download_zip(session_id: str):

    if session_id not in SESSIONS:
        return {"error": "Session not found"}

    folder = SESSIONS[session_id]["folder"]

    zip_path = create_zip(folder)

    return FileResponse(zip_path, filename="portfolio.zip")


# ===== Edit Portfolio =====
@app.post("/edit")
def edit_portfolio(data: EditRequest):

    if data.session_id not in SESSIONS:
        return {"error": "Session not found"}

    current_files = SESSIONS[data.session_id]["files"]

    edit_prompt = f"""
Current portfolio code:

HTML:
{current_files["index.html"]}

CSS:
{current_files["style.css"]}

JS:
{current_files["script.js"]}

User modification:
{data.instruction}

Return updated files in JSON:

{{
 "index.html": "...",
 "style.css": "...",
 "script.js": "..."
}}
"""

    response = llm.invoke(edit_prompt)
    cleaned = clean_llm_output(response.content)

    try:
        updated = json.loads(cleaned)
    except:
        return {"error": "Update failed"}

    folder = save_files(data.session_id, updated)

    SESSIONS[data.session_id]["files"] = updated

    return {
        "message": "Portfolio updated",
        "preview_url": f"/preview/{data.session_id}",
        "download_zip": f"/download/{data.session_id}"
    }
