⚡ Ollama Gradio Chat UI

A **fast, lightweight web UI** for chatting with **local Ollama models**, featuring:

* 🔥 Real-time **streaming responses**
* 🧠 **Conversational memory**
* 🔄 **Live model switching**
* ⚡ Extremely **low-latency performance**
* 🌐 Works with **remote Ollama endpoints**

This is designed to be a **minimal, fast alternative to OpenWebUI**, without heavy backend services or bloated dependencies.

---

## ✨ Features

* **Dynamic model dropdown**

  * Automatically fetches models from your Ollama endpoint
* **Live streaming responses**

  * Near CLI-level speed
* **Conversation memory**

  * Keeps context across multiple turns
* **Reset conversation button**
* **Clean, fast UI**
* **Runs anywhere Gradio runs**

---

## 📸 Preview

> Simple fast chat UI — no bloated backend, no databases, no slow startup.

---

## 🧰 Requirements

* Python **3.9+**
* Ollama server (local or remote)
* Recommended: Python virtual environment

---

## 🚀 Installation

### 1️⃣ Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/ollama-gradio-ui.git
cd ollama-gradio-ui
```

---

### 2️⃣ Create virtual environment

```bash
python3 -m venv gradio_env
source gradio_env/bin/activate
```

---

### 3️⃣ Install dependencies

```bash
pip install gradio requests
```

---

## ⚙️ Configuration

Edit this line in the script:

```python
OLLAMA_URL = "http://10.0.0.98:11434"
```

Change it to your Ollama server:

* Local:

  ```
  http://localhost:11434
  ```
* Remote:

  ```
  http://<OLLAMA_SERVER_IP>:11434
  ```

---

## ▶️ Running

```bash
python3 ollama_gradio_ui.py
```

Then open:

```
http://localhost:8081
```

---

## 🔄 Live Model Switching

Models are **auto-discovered** from:

```
/v1/models
```

This allows:

* Switching models instantly
* Zero restarts
* No config changes

---

## 🧠 Conversational Memory

Conversation context is automatically preserved.

You can adjust memory depth:

```python
MAX_MEMORY = 5
```

This means:

* Last **5 user + assistant message pairs** are retained

---

## ⚡ Performance Optimizations

This UI is optimized for:

* Streaming inference
* Minimal latency
* Zero backend bloat
* No database
* No vector store
* No embeddings

This gives **near CLI-level performance**.

---

## 🛠 Customization Options

You can easily add:

* System prompts
* Temperature control
* Token limit sliders
* Prompt templates
* Model-specific tuning

---

## 🆚 Why Not OpenWebUI?

| Feature         | This UI     | OpenWebUI  |
| --------------- | ----------- | ---------- |
| Startup time    | ⚡ Instant   | 🐢 Slow    |
| Memory usage    | 🪶 Very low | 🧱 Heavy   |
| Model switching | ✅ Instant   | ⚠️ Limited |
| Latency         | ⚡ Near CLI  | 🐢 Slower  |
| Complexity      | 🟢 Minimal  | 🔴 High    |

---

## 🔒 Security

* No telemetry
* No cloud calls
* Fully self-hosted
* Local network friendly

---

## 📜 License

MIT License — free to use, modify, and distribute.

---

## ⭐ Star the Repo

If this helped replace OpenWebUI or made your workflow faster — **give it a star ⭐** 😄
