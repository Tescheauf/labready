const form = document.querySelector("#chat-form");
const input = document.querySelector("#message");
const log = document.querySelector("#chat-log");
const sendButton = document.querySelector("#send");
const statusLabel = document.querySelector("#status");

function addMessage(text, role) {
  const article = document.createElement("article");
  article.className = `message ${role}`;
  const paragraph = document.createElement("p");
  paragraph.textContent = text;
  article.appendChild(paragraph);
  log.appendChild(article);
  log.scrollTop = log.scrollHeight;
  return article;
}

function setBusy(busy) {
  sendButton.disabled = busy;
  input.disabled = busy;
  statusLabel.textContent = busy ? "Thinking..." : "Local";
}

async function sendMessage(message) {
  addMessage(message, "user");
  const thinking = addMessage("Thinking...", "assistant thinking");
  setBusy(true);
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    const data = await response.json().catch(() => ({}));
    thinking.remove();
    if (!response.ok) {
      addMessage(data.error || "Something went wrong.", "assistant error");
      return;
    }
    addMessage(data.reply || "(No text returned.)", "assistant");
  } catch (error) {
    thinking.remove();
    addMessage(
      "Cannot reach the Python server. Check that server.py is still running.",
      "assistant error",
    );
  } finally {
    setBusy(false);
    input.focus();
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message) {
    return;
  }
  input.value = "";
  input.style.height = "auto";
  sendMessage(message);
});

input.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});

input.addEventListener("input", () => {
  input.style.height = "auto";
  input.style.height = `${Math.min(input.scrollHeight, 120)}px`;
});

input.focus();
