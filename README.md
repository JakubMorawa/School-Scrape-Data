## 📊 School Data Analysis

![screenshot](DataScoreVSMath.png)

This project analyzes scraped school data <a href = "https://www.usnews.com/education/best-high-schools/illinois/districts/chicago-public-schools-110570">(from U.S. News pages)</a> and visualizes relationships between different metrics such as School Score, Math Proficiency, Graduation Rate, and more.

## 🧹 Features

✔️ Uses pyautogui to move mouse to bypass bot blocking system

✔️ Scrapes school pages and extracts structured data

✔️ Cleans and filters missing or invalid values

✔️ Saves results into JSON files for reuse

✔️ Generates scatter plots comparing different metrics

✔️ Includes emergency ESC-to-stop functionality

<h2>⚠️ Important Setup Warning</h2>

<p><strong>Notice:</strong> This project will <em>not</em> work out of the box. It relies on simulated mouse clicks to interact with your browser’s Developer Tools, so you must manually configure your mouse positions.</p>

<p>Before running the scraper, set the correct screen coordinates for the following positions:</p>

<ul>
  <li><strong>adBlockerPosition</strong> – The “X” button to close the ad-blocker popup (if it appears).</li>
  <li><strong>htmlPosition</strong> – The exact location of the HTML tab in the browser’s Inspect Element panel.</li>
  <li><strong>copyPosition</strong> – The button that opens the copy menu after selecting the HTML root.</li>
  <li><strong>copyHTMLPosition</strong> – The button that copies the entire HTML source code.</li>
  <li><strong>loadMorePosition</strong> – The position of the “Load More” button (or equivalent) to load more content before scraping.</li>
</ul>

<p>These positions vary depending on:</p>
<ul>
  <li>Screen resolution</li>
  <li>Browser window size</li>
  <li>DevTools layout</li>
  <li>OS scaling settings</li>
</ul>

<p>Use the <code>findMouse.py</code> module to record your positions for your own system before running the script.</p>

<h2>📁 Project Structure</h2>

<pre>
/
├── dataAnalyze.py        # Data analysis + scatter plots
├── findMouse.py          # Allows you to configure mouse placement
├── frontPage.txt         # Txt file that holds the copy-pasted HTML pages
├── getFrontPage.py       # Script for the front page: scrolls and copies HTML code
├── frontPageScraper.py   # Turns the front page into school names and links
├── pageScraper.py        # Scrapes each page for each school stat
├── schoolsData.json      # Final processed dataset
├── DataScoreVSMath.png   # Example plot screenshot
└── README.md
</pre>
## 📦 Requirements

Install dependencies with:
```bash
 
pip install matplotlib numpy asyncio pyperclip bs4 pynput pyautogui
 
```
▶️ Running the Analysis
python dataAnalyze.py

