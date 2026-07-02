// static/js/menu-carousel.js
// ======================================================
// CZARINA'S RESTAURANT — Infinite Momentum Carousel (Refined + Fixed)
// - seamless infinite loop (no white flash)
// - momentum drag/swipe physics
// - next/prev always work even after modal
// ======================================================

document.addEventListener("DOMContentLoaded", () => {
  const carousels = document.querySelectorAll(".custom-carousel");

  carousels.forEach((carousel) => {
    const track = carousel.querySelector(".carousel-track");
    if (!track) return;

    let slides = Array.from(track.querySelectorAll("img"));
    if (slides.length === 0) return;

    const prevBtn = carousel.querySelector(".carousel-btn.prev");
    const nextBtn = carousel.querySelector(".carousel-btn.next");

    // Clone edges for infinite scroll illusion
    const firstClone = slides[0].cloneNode(true);
    const lastClone = slides[slides.length - 1].cloneNode(true);
    track.appendChild(firstClone);
    track.insertBefore(lastClone, slides[0]);
    slides = Array.from(track.querySelectorAll("img"));

    let index = 1;
    let isDragging = false;
    let startX = 0;
    let currentTranslate = 0;
    let prevTranslate = 0;
    let velocity = 0;
    let lastTime = 0;
    let lastX = 0;
    let animationFrame;
    let isAnimating = false;
    let queuedMove = 0;

    const isTouch = "ontouchstart" in window || navigator.maxTouchPoints > 0;
    const friction = isTouch ? 0.96 : 0.955;
    const minVelocity = 0.25;
    const swipeThreshold = 0.18;

    function updateClasses() {
      slides.forEach((s) => s.classList.remove("prev", "active", "next", "hidden"));
      const total = slides.length;
      const prevIndex = (index - 1 + total) % total;
      const nextIndex = (index + 1) % total;

      slides[prevIndex].classList.add("prev");
      slides[index].classList.add("active");
      slides[nextIndex].classList.add("next");

      slides.forEach((s, i) => {
        s.style.transition = "opacity 0.4s ease, transform 0.4s ease";
        if (![prevIndex, index, nextIndex].includes(i)) {
          s.classList.add("hidden");
        }
      });
    }

    function setTranslateX(x) {
      track.style.transform = `translate3d(${x}px, 0, 0)`;
    }

    function getTargetTranslate(i) {
      const slideWidth = slides[0].offsetWidth;
      const gap = parseFloat(getComputedStyle(track).gap) || 30;
      const totalOffset = (slideWidth + gap) * i;
      const centerOffset = (carousel.offsetWidth / 2) - (slideWidth / 2);
      return centerOffset - totalOffset;
    }

    // === FIXED: Smooth infinite animation without flash ===
    function animateToIndex(i, instant = false) {
      if (instant) {
        index = i;
        track.style.transition = "none";
        const target = getTargetTranslate(index);
        setTranslateX(target);
        prevTranslate = target;
        updateClasses();
        return;
      }

      if (isAnimating) {
        queuedMove += i - index > 0 ? 1 : -1;
        return;
      }

      isAnimating = true;
      index = i;
      const target = getTargetTranslate(index);
      track.style.transition = "transform 0.75s cubic-bezier(.25,1,.33,1)";
      setTranslateX(target);
      prevTranslate = target;

      setTimeout(updateClasses, 150);

      track.addEventListener(
        "transitionend",
        () => {
          isAnimating = false;

          // --- FIX: No white flash via double RAF reset ---
          if (index === slides.length - 1) {
            index = 1;
            const resetTarget = getTargetTranslate(index);
            requestAnimationFrame(() => {
              track.style.transition = "none";
              setTranslateX(resetTarget);
              requestAnimationFrame(() => {
                prevTranslate = resetTarget;
              });
            });
          } else if (index === 0) {
            index = slides.length - 2;
            const resetTarget = getTargetTranslate(index);
            requestAnimationFrame(() => {
              track.style.transition = "none";
              setTranslateX(resetTarget);
              requestAnimationFrame(() => {
                prevTranslate = resetTarget;
              });
            });
          }

          updateClasses();

          if (queuedMove !== 0) {
            const nextIndex = index + Math.sign(queuedMove);
            queuedMove -= Math.sign(queuedMove);
            requestAnimationFrame(() => animateToIndex(nextIndex));
          }
        },
        { once: true }
      );
    }

    function moveNext() {
      animateToIndex(index + 1);
    }

    function movePrev() {
      animateToIndex(index - 1);
    }

    // === Momentum Drag Support ===
    function startDrag(e) {
      if (isAnimating) return;
      isDragging = true;
      startX = e.touches ? e.touches[0].clientX : e.clientX;
      track.style.transition = "none";
      currentTranslate = prevTranslate;
      lastTime = Date.now();
      velocity = 0;
      lastX = startX;
    }

    function dragMove(e) {
      if (!isDragging) return;
      const x = e.touches ? e.touches[0].clientX : e.clientX;
      const delta = x - startX;
      const now = Date.now();
      const dt = now - lastTime;

      if (dt > 0) velocity = (x - lastX) / dt;
      lastX = x;
      lastTime = now;

      setTranslateX(currentTranslate + delta);
    }

    function endDrag(e) {
      if (!isDragging) return;
      isDragging = false;

      const x = e.changedTouches ? e.changedTouches[0].clientX : e.clientX;
      const delta = x - startX;
      const slideWidth = slides[0].offsetWidth + (parseFloat(getComputedStyle(track).gap) || 30);
      const movedSlides = -delta / slideWidth;

      let newIndex = index;
      if (Math.abs(movedSlides) > swipeThreshold || Math.abs(velocity) > 0.35) {
        newIndex += movedSlides > 0 ? -1 : 1;
      }

      let target = getTargetTranslate(newIndex);
      let current = getComputedTranslateX(track);
      let momentum = velocity * (isTouch ? 1200 : 1000);
      cancelAnimationFrame(animationFrame);

      function momentumStep() {
        momentum *= friction;
        current += momentum * (1 / 60);
        setTranslateX(current);
        if (Math.abs(momentum) > minVelocity) {
          animationFrame = requestAnimationFrame(momentumStep);
        } else {
          animateToIndex(newIndex);
        }
      }
      momentumStep();
    }

    function getComputedTranslateX(el) {
      const style = window.getComputedStyle(el);
      const matrix = new DOMMatrixReadOnly(style.transform);
      return matrix.m41;
    }

    // === Lightbox Support (FIXED) ===
    const lightboxModal = document.getElementById("lightboxModal");
    const lightboxImage = document.getElementById("lightboxImage");
    const lightboxCaption = document.getElementById("lightboxCaption");
    const lightboxClose = lightboxModal.querySelector(".close"); // fix: scoped close

    function openLightbox(img) {
      lightboxImage.src = img.src;
      lightboxCaption.textContent = img.alt;
      lightboxModal.style.display = "block";
      document.body.style.overflow = "hidden";
    }

    function closeLightbox() {
      lightboxModal.style.display = "none";
      document.body.style.overflow = "auto";
      // fix: re-enable controls cleanly
      isAnimating = false;
      queuedMove = 0;
    }

    slides.forEach((slide, i) => {
      slide.addEventListener("click", () => {
        if (slide.classList.contains("active")) {
          openLightbox(slide);
        } else {
          animateToIndex(i);
        }
      });
    });

    lightboxClose.addEventListener("click", closeLightbox);
    lightboxModal.addEventListener("click", (e) => {
      if (e.target === lightboxModal) closeLightbox();
    });

    // === Buttons ===
    nextBtn.addEventListener("click", moveNext);
    prevBtn.addEventListener("click", movePrev);

    // === Keyboard Support ===
    carousel.setAttribute("tabindex", "0");
    carousel.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") moveNext();
      if (e.key === "ArrowLeft") movePrev();
    });

    // === Pointer / Touch Events ===
    track.addEventListener("mousedown", startDrag);
    track.addEventListener("touchstart", startDrag, { passive: true });
    window.addEventListener("mousemove", dragMove);
    window.addEventListener("touchmove", dragMove, { passive: false });
    window.addEventListener("mouseup", endDrag);
    window.addEventListener("touchend", endDrag);

    // === Resize ===
    window.addEventListener("resize", () => animateToIndex(index, true));

    // === Initialize ===
    updateClasses();
    animateToIndex(index, true);
  });
});
