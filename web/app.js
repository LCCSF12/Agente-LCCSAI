const API_URL = "/api/chat";

const form = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");
const messages = document.getElementById("messages");
const welcome = document.getElementById("welcome");
const newChat = document.getElementById("newChat");

function addMessage(role, text, extraClass = "") {
  const row = document.createElement("div");
  row.className = `message ${role}`;
  if (role === "assistant") {
    const avatar = document.createElement("div");
    avatar.className = "message-avatar robot-avatar";

    avatar.innerHTML = `
        <div class="robot">
            <div class="robot-antenna"></div>

            <div class="robot-head">
                <div class="robot-eyes">
                    <span></span>
                    <span></span>
                </div>

                <div class="robot-mouth"></div>
            </div>
        </div>
    `;

    row.appendChild(avatar);
}
  const bubble = document.createElement("div");
  bubble.className = `bubble ${extraClass}`;
  bubble.textContent = text;
  row.appendChild(bubble);
  messages.appendChild(row);
  messages.scrollTop = messages.scrollHeight;
  return row;
}

async function sendMessage(text) {
  const message = text.trim();
  if (!message || sendButton.disabled) return;

  welcome.style.display = "none";
  addMessage("user", message);
  input.value = "";
  resizeInput();
  sendButton.disabled = true;
  const pending = addMessage("assistant", "Pensando…", "typing");

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message })
    });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
      throw new Error(data.detail || `Erro HTTP ${response.status}`);
    }
    pending.querySelector(".bubble").textContent =
      data.answer ?? data.response ?? "O agente retornou uma resposta vazia.";
    pending.querySelector(".bubble").classList.remove("typing");
  } catch (error) {
    const bubble = pending.querySelector(".bubble");
    bubble.textContent = `Não consegui conectar ao agente. Verifique se o servidor está ativo e tente novamente. (${error.message})`;
    bubble.classList.remove("typing");
    bubble.classList.add("error");
  } finally {
    sendButton.disabled = false;
    input.focus();
    messages.scrollTop = messages.scrollHeight;
  }
}

function resizeInput() {
  input.style.height = "auto";
  input.style.height = `${Math.min(input.scrollHeight, 180)}px`;
}

form.addEventListener("submit", event => {
  event.preventDefault();
  sendMessage(input.value);
});
input.addEventListener("input", resizeInput);
input.addEventListener("keydown", event => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});
document.querySelectorAll("[data-prompt]").forEach(button => {
  button.addEventListener("click", () => sendMessage(button.dataset.prompt));
});
newChat.addEventListener("click", () => {
  messages.replaceChildren();
  welcome.style.display = "";
  input.value = "";
  resizeInput();
  input.focus();
});
document.getElementById("knowledgeNav").addEventListener("click", () => {
  addMessage("assistant", "A consulta à base de conhecimento é feita pelo agente. Pergunte sobre um documento ou tema disponível.");
});
