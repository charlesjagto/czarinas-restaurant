// Menu page: category filtering + dish photo lightbox.
document.addEventListener("DOMContentLoaded", () => {
  // --- Category filter ---
  const buttons = document.querySelectorAll(".filter-btn");
  const sections = document.querySelectorAll(".menu-category-block");

  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      buttons.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      const selected = btn.dataset.category;
      sections.forEach((sec) => {
        sec.hidden = selected !== "all" && sec.dataset.category !== selected;
      });
    });
  });

  // --- Lightbox (native <dialog>: Esc-to-close and focus handling built in) ---
  const dialog = document.getElementById("dishLightbox");
  if (!dialog) return;

  const image = document.getElementById("lightboxImage");
  const caption = document.getElementById("lightboxCaption");

  document.querySelectorAll(".dish-photo").forEach((btn) => {
    btn.addEventListener("click", () => {
      const thumb = btn.querySelector("img");
      image.src = thumb.currentSrc || thumb.src;
      image.alt = thumb.alt;
      caption.textContent = thumb.alt;
      dialog.showModal();
    });
  });

  dialog.querySelector(".lightbox-close").addEventListener("click", () => dialog.close());

  // Click on the backdrop (outside the image) closes the dialog.
  dialog.addEventListener("click", (e) => {
    if (e.target === dialog) dialog.close();
  });
});
