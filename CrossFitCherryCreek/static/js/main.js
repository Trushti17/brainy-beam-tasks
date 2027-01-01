document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll(".status-modal").forEach(function (modalElement) {
    const modal = bootstrap.Modal.getOrCreateInstance(modalElement);
    modal.show();
  });
});