# AI Agent Frontend Testing Guide

## 🎬 Video Recording Instructions

Your Customer Order Portal is now running with AI agents! Here's how to test and record it:

### Services Running:
- ✅ Frontend: http://localhost:5173
- ✅ Backend AI Chatbot: http://localhost:8000
- ✅ Ollama (AI Model): localhost:11434

---

## 📹 How to Record a Video Demo

### Option 1: Windows Game Bar (Built-in)
1. Press `Windows + G` to open Game Bar
2. Click the **Record button** (circle icon)
3. Open your browser to http://localhost:5173
4. Perform the test scenarios below
5. Press `Windows + Alt + R` to stop recording
6. Video saves to `C:\Users\[YourName]\Videos\Captures\`

### Option 2: OBS Studio (Recommended for Quality)
1. Download OBS Studio (free): https://obsproject.com/
2. Add "Display Capture" or "Window Capture"
3. Click "Start Recording"
4. Perform tests
5. Click "Stop Recording"

---

## 🧪 Test Scenarios to Demonstrate

### Test Case 1: Returns Request
**Steps:**
1. Open http://localhost:5173 in your browser
2. Look for the **chat bubble icon** in the bottom-right corner
3. Click to open the AI Assistant widget
4. Type: **"I need to return my laptop because it's defective"**
5. Click Send
6. **Wait 5-10 seconds** for the AI agent to respond

**Expected Behavior:**
```
AI: I'll help you with that return...
[Agent routes to RETURNS specialist]
[Shows return process information]
```

---

### Test Case 2: Order Status Check
**Steps:**
1. In the same chat, type: **"Where is my order #12345?"**
2. Click Send
3. Wait for response

**Expected Behavior:**
```
AI: Let me check your order status...
[Agent routes to ORDER specialist]
[Provides order information]
```

---

### Test Case 3: Fraud Concern
**Steps:**
1. Type: **"I see suspicious charges on my account"**
2. Send

**Expected Behavior:**
```
AI: I take security very seriously...
[Agent routes to FRAUD specialist]
[Initiates fraud investigation process]
```

---

### Test Case 4: Escalation
**Steps:**
1. Type: **"This is unacceptable! I demand to speak to a manager"**
2. Send

**Expected Behavior:**
```
AI: I understand your frustration...
[Agent routes to ESCALATION specialist]
[Creates escalation case]
```

---

### Test Case 5: Inventory Check
**Steps:**
1. Type: **"Do you have the new MacBook Pro in stock?"**
2. Send

**Expected Behavior:**
```
AI: Let me check our inventory...
[Agent routes to INVENTORY specialist]
[Checks stock levels]
```

---

## 🎥 Video Content Checklist

Make sure your recording shows:

✅ **Opening the portal** - Navigate to http://localhost:5173
✅ **Clicking the chat widget** - Bottom-right floating button
✅ **Chat window opening** - Shows "AI Assistant" header
✅ **Typing a message** - Clear view of what you're typing
✅ **AI Processing** - "Processing your request..." message
✅ **AI Response** - Full agent response visible
✅ **Multiple scenarios** - At least 2-3 different types of queries
✅ **Response times** - Show the AI working in real-time
✅ **Different agent routing** - Demonstrate various specialist agents

---

## 🖼️ What to Highlight in the Video

### 1. **Initial State**
- Show the main portal dashboard
- Point out the chat widget button

### 2. **Chat Interaction**
- Smooth opening of chat window
- Clear message input
- Real-time AI processing

### 3. **Agent Intelligence**
- Different types of queries
- Appropriate routing to specialists
- Contextual responses

### 4. **UI/UX**
- Clean, modern interface
- Responsive chat bubble
- Professional appearance

---

## 📊 Behind-the-Scenes (Explain in Video)

While users see a simple chat interface, behind the scenes:

1. **Orchestrator Agent** analyzes the query
2. **Routes** to the appropriate specialist:
   - Order Agent → Order processing
   - Fraud Agent → Security checks
   - Returns Agent → Return handling
   - Inventory Agent → Stock queries
   - Escalation Agent → Management escalation
   - Salesforce Agent → CRM sync

3. **LLM (llama3.2:1b)** processes natural language
4. **Response** sent back to frontend

---

## 🐛 Troubleshooting

### Chat doesn't open?
- Check developer console (F12) for errors
- Verify frontend is running: http://localhost:5173

### "Can't connect to AI agents" error?
- Ensure backend is running: http://localhost:8000/health
- Check: http://localhost:8000/docs (FastAPI docs)

### Slow responses?
- Normal! AI processing takes 5-15 seconds
- Using llama3.2:1b (smaller model)
- For faster responses, switch to llama3.1:8b

### Ollama errors?
```powershell
# Check Ollama status
ollama list

# Restart if needed
ollama serve
```

---

## 🎯 Quick Test Script

```powershell
# 1. Check all services are running
curl http://localhost:5173  # Frontend (should return HTML)
curl http://localhost:8000/health  # Backend (should return {"status":"healthy"})

# 2. Test the chatbot API directly
$body = @{
    message = "I need help with my order"
    user_email = "test@example.com"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/chatbot/chat" `
    -Method Post `
    -Body $body `
    -ContentType "application/json"
```

---

## 📝 Sample Video Script

**"Hello! Today I'm demonstrating our AI-powered Customer Order Portal with multi-agent intelligence.**

**[Show main dashboard]**

**You can see our clean, modern interface built with React and TypeScript.**

**[Click chat widget]**

**Here's our AI Assistant - powered by 7 specialized agents running on Ollama's open-source models.**

**[Type: "I need to return my laptop"]**

**Watch as the AI intelligently routes this to the Returns specialist...**

**[Wait for response]**

**Notice how it understands the context and provides relevant information.**

**[Type: "Check my order #12345"]**

**Now it's routing to the Order specialist for status tracking...**

**[Show response]**

**All of this is running locally with no dependency on external APIs - completely open-source!"**

---

## 🚀 Ready to Record!

Your setup is complete. Just:
1. Start recording with your preferred tool
2. Open http://localhost:5173
3. Follow the test scenarios above
4. Show different agent capabilities
5. Stop recording

**Video Duration:** 2-5 minutes recommended

Good luck! 🎬
