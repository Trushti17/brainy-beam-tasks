document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll("form").forEach(function (form) {
    const classSelect = form.querySelector('select[name="title"]');
    const trainerSelect = form.querySelector('select[name="trainer"]');
    if (!classSelect || !trainerSelect) {
      return;
    }

    function filterTrainers() {
      const selectedClass = classSelect.value;
      Array.from(trainerSelect.options).forEach(function (option) {
        if (!option.value) {
          option.hidden = false;
          return;
        }
        option.hidden = Boolean(
          selectedClass && option.dataset.specialization !== selectedClass
        );
      });

      const selectedTrainer = trainerSelect.selectedOptions[0];
      if (selectedTrainer && selectedTrainer.hidden) {
        trainerSelect.value = "";
      }
    }

    classSelect.addEventListener("change", filterTrainers);
    filterTrainers();
  });

  const modals = document.querySelectorAll(".status-modal");

  modals.forEach(function (modalElement) {
    modalElement.classList.add("is-visible");
    modalElement.setAttribute("aria-hidden", "false");

    modalElement.querySelectorAll("[data-modal-close]").forEach(function (button) {
      button.addEventListener("click", function () {
        modalElement.classList.remove("is-visible");
        modalElement.setAttribute("aria-hidden", "true");
      });
    });

    modalElement.addEventListener("click", function (event) {
      if (event.target === modalElement) {
        modalElement.classList.remove("is-visible");
        modalElement.setAttribute("aria-hidden", "true");
      }
    });
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
      modals.forEach(function (modalElement) {
        modalElement.classList.remove("is-visible");
        modalElement.setAttribute("aria-hidden", "true");
      });
    }
  });
});