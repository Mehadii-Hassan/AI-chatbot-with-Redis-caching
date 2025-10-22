<h1 align="center">🤖 FastAPI Redis Chatbot</h1>

<p align="center">
An AI-powered chatbot built with <b>FastAPI</b> and <b>Redis</b> caching to deliver fast, efficient responses by avoiding redundant AI calls.
</p>

<hr>

<h2>⚙️ Features</h2>
<ul>
  <li>🚀 FastAPI Endpoint: POST /chat for handling user queries</li>
  <li>🧠 AI Response Generator: Generates mock AI responses for incoming queries</li>
  <li>📦 Redis Cache: Stores responses to avoid repeated processing</li>
  <li>⏱️ Expiration Logic: Cached responses expire after 10 minutes</li>
  <li>📊 Logging: Logs cache hits and misses in the console</li>
</ul>

<hr>

<h2>📂 File Structure</h2>
<pre>
fastapi-redis-chatbot/
├── app/
│   ├── main.py           (FastAPI server & endpoint logic)
│   ├── cache.py          (Redis connection & cache helpers)
│   └── ai_engine.py      (Mock AI response generator)
├── requirements.txt      (Python dependencies)
</pre>

<hr>

<h2>🚀 Setup Instructions</h2>

<ol>
  <li>Clone the repository</li>
  <pre><code>git clone https://github.com/your-username/https://github.com/Mehadii-Hassan/AI-chatbot-with-Redis-caching
cd fastapi-redis-chatbot</code></pre>

  <li>Create a Python virtual environment & install dependencies</li>
  <pre><code>python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
pip install -r requirements.txt</code></pre>

  <li>Start Redis server locally</li>
  <pre><code>redis-server</code></pre>

  <li>Run the FastAPI server</li>
  <pre><code>uvicorn app.main:app --reload</code></pre>
</ol>

<hr>

<h2>💡 Example Usage</h2>

<p><b>Request:</b></p>
<pre><code>
POST /chat
{
  "query": "What is AI?"
}
</code></pre>

<p><b>Response:</b></p>
<pre><code>
{
  "query": "What is AI?",
  "response": "AI response to: What is AI?",
  "cached": true
}
</code></pre>

<p>✅ Output:</p>
<ul>
  <li>Returns cached response if available</li>
  <li>Otherwise generates new response and stores it</li>
</ul>

<hr>


<h2>🙌 Credits</h2>
<p>
Built with <b>FastAPI</b>, <b>Redis</b>, and <b>Python</b>.
</p>

<p align="center">⭐ Star this repo if you find it useful!</p>
