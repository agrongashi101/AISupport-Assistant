const textarea = document.querySelector("textarea");
const form = document.querySelector("form");

textarea.addEventListener("keydown", function (event) {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();

    showLoading();

    form.submit();
  }
});

function showLoading() {
  const existing = document.querySelector(".loading");

  if (existing) return;

  const chatBox = document.querySelector(".chat-box");

  const loading = document.createElement("div");

  loading.classList.add("loading");

  loading.innerHTML = "🤖 AI is thinking...";

  chatBox.appendChild(loading);
}

window.onload = function () {
  window.scrollTo({
    top: document.body.scrollHeight,
    behavior: "smooth",
  });
};

form.addEventListener("submit", () => {
  setTimeout(() => {
    textarea.value = "";
  }, 100);
});
