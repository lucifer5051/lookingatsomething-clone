# Looking At Something - Clone

This is a local clone of the interactive digital artwork [lookingatsomething.com](https://www.lookingatsomething.com/) created by Rafaël Rozendaal in 2013.

The original artwork is a frontend-based interactive canvas powered by the CreateJS suite (EaselJS, TweenJS), responding to mouse/touch interactions to change the weather dynamically (rain, birds, thunder), complete with reactive background audio.

## 🚀 How to Run Locally

You can run this project locally without any complex backend setup.

### Option 1: Using the Batch Script (Windows)
1. Simply double-click the `start.bat` file in the project directory.
2. This will start a local Python HTTP server and automatically open your default browser to view the artwork.

### Option 2: Manual Start (Any OS)
1. Ensure you have Python installed on your system.
2. Open a terminal in the project directory.
3. Start a local server:
   ```bash
   python -m http.server 8000
   ```
4. Open your web browser and navigate to: `http://localhost:8000`

## 📁 Repository Structure
- `index.html` - The main entry point.
- `html/` - Contains the core application files, including libraries (`easeljs`, `tweenjs`), scripts (`main.js`, `Weather.js`), and audio assets (`sounds/`).
- `start.bat` - Windows shortcut script to launch the local server.
- `download.py` / `download_audio.py` - The scraping scripts used to download the assets.

## 📝 Credits
- Original Artwork by [Rafaël Rozendaal](https://www.newrafael.com/)
- Code by Reinier Feijen (Box Of Chocolates)
