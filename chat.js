const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const messages = document.getElementById("messages");
const sendButton = document.getElementById("send-button");
const welcome = document.getElementById("welcome");

function addMessage(text, who) {
  const row = document.createElement("div");
  row.className = `message ${who}`;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  row.appendChild(bubble);
  messages.appendChild(row);
  row.scrollIntoView({ behavior: "smooth", block: "end" });
  return row;
}

async function sendMessage(message) {
  if (welcome) welcome.hidden = true;
  addMessage(message, "user");
  const waiting = addMessage("KusumRaj AI is thinking...", "assistant");
  sendButton.disabled = true;
  input.disabled = true;
  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify({ message })
    });
    const raw = await response.text();
    let data;
    try { data = JSON.parse(raw); }
    catch (_error) { throw new Error(`Server returned an unexpected response (HTTP ${response.status}). Check that python app.py is running.`); }
    if (!response.ok) throw new Error(data.response || `Request failed: HTTP ${response.status}`);
    waiting.querySelector(".bubble").textContent = data.response || data.reply || "I couldn't generate a reply just now.";
  } catch (error) {
    waiting.querySelector(".bubble").textContent = "⚠ " + error.message;
    waiting.classList.add("error");
  } finally {
    sendButton.disabled = false;
    input.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message) return;
  input.value = "";
  input.style.height = "auto";
  sendMessage(message);
});

document.querySelectorAll(".suggestion").forEach((button) => {
  button.addEventListener("click", () => {
    const prompts = {
      "Get creative": "Help me brainstorm some creative ideas.",
      "Write code": "Help me write code for a project.",
      "Learn something": "Teach me an interesting topic in a simple way."
    };
    sendMessage(prompts[button.querySelector("b")?.textContent] || button.textContent.trim());
  });
});

document.getElementById("new-chat").addEventListener("click", () => {
  messages.replaceChildren();
  if (welcome) welcome.hidden = false;
  input.value = "";
  input.focus();
});

input.addEventListener("input", () => {
  input.style.height = "auto";
  input.style.height = `${Math.min(input.scrollHeight, 140)}px`;
});
input.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});
