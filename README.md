# KusumRaj AI — Premium Edition

A responsive, futuristic AI chat interface for the existing Flask + Groq project.

## What's new
- Warm orange-and-cream theme with orange accents
- Only the supplied Kusumraj school logo is used as project imagery
- Responsive desktop sidebar and mobile layout
- Welcome screen with useful prompt starters
- New conversation button, auto-growing message box, and chat loading/error states
- Existing Flask `/chat` endpoint and Groq integration preserved

## Setup (Windows)
1. Install Python 3.10+.
2. Open Command Prompt in this project folder.
3. Create and activate a virtual environment (recommended):
   ```bat
   python -m venv venv
   venv\Scripts\activate
   ```
4. Install dependencies:
   ```bat
   pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env` and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=openai/gpt-oss-120b
   ```
6. Start the app:
   ```bat
   python app.py
   ```
7. Open http://127.0.0.1:5000 in your browser.

## Notes
- Keep `.env` private. Never share your API key or upload it publicly.
- The exact supplied Kusumraj school logo is stored locally at `static/images/kusumraj-school-logo.jpg`.
- Google Fonts are optional; if offline, the interface falls back to system sans-serif fonts.

- Added the supplied KusumRaj Educational Institutions horizontal logo to the desktop sidebar and mobile header.
- Added the supplied Kusumraj Maslam Public School crest to the sidebar branding panel.
- Both supplied logo files are bundled locally in `static/images/`; no external image hosting is required.


## Exact school logo
- The school logo is the exact image supplied in the latest user upload, stored as `static/images/kusumraj-school-logo.jpg`.
- The same local image is used in the welcome identity and sidebar branding.


## Branding update
- Removed the alternate institution logo and decorative AI artwork.
- Kept only the exact user-supplied Kusumraj school logo image.
- Updated the full interface to a warm orange, cream, and white colour theme.
