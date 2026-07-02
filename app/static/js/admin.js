// Admin dashboard: confirmation prompts for destructive actions.
// (Inline onsubmit handlers are blocked by the site's CSP.)
document.addEventListener("submit", (event) => {
  const message = event.target.dataset.confirm;
  if (message && !window.confirm(message)) {
    event.preventDefault();
  }
});
