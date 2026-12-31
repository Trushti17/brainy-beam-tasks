// Bootstrap provides the responsive menu and collapsible workout information.
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form").forEach(form => {
    form.addEventListener("submit", () => {
      if (form.checkValidity()) {
        const button = form.querySelector("button");
        if (button) { button.disabled = true; button.textContent = "Please wait..."; }
      }
    });
  });
});
