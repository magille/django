(() => {
  const revealItems = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealItems.forEach((item) => revealObserver.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("is-visible"));
  }

  const setupCarousel = ({
    rootSelector,
    trackSelector,
    slideSelector,
    dotsSelector,
    previousSelector,
    nextSelector,
    multiSlide = true,
  }) => {
    const carousel = document.querySelector(rootSelector);
    if (!carousel) return;

    const track = carousel.querySelector(trackSelector);
    const slides = [...carousel.querySelectorAll(slideSelector)];
    const dots = carousel.querySelector(dotsSelector);
    const previous = document.querySelector(previousSelector);
    const next = document.querySelector(nextSelector);
    let index = 0;
    let timer;
    const visibleSlides = () => (
      !multiSlide ? 1 : window.innerWidth >= 1000 ? 3 : window.innerWidth >= 720 ? 2 : 1
    );

    const render = () => {
      const visible = visibleSlides();
      const maxIndex = Math.max(0, slides.length - visible);
      index = Math.min(index, maxIndex);
      track.style.transform = `translateX(-${index * (100 / visible)}%)`;
      dots.innerHTML = "";
      for (let position = 0; position <= maxIndex; position += 1) {
        const dot = document.createElement("button");
        dot.type = "button";
        dot.className = `carousel-dot${position === index ? " is-active" : ""}`;
        dot.setAttribute("aria-label", `Show slide ${position + 1}`);
        dot.addEventListener("click", () => {
          index = position;
          render();
          restart();
        });
        dots.appendChild(dot);
      }
    };

    const move = (step) => {
      const maxIndex = Math.max(0, slides.length - visibleSlides());
      index = (index + step + maxIndex + 1) % (maxIndex + 1);
      render();
    };
    const restart = () => {
      window.clearInterval(timer);
      timer = window.setInterval(() => move(1), 6000);
    };

    previous.addEventListener("click", () => { move(-1); restart(); });
    next.addEventListener("click", () => { move(1); restart(); });
    window.addEventListener("resize", render);
    carousel.addEventListener("mouseenter", () => window.clearInterval(timer));
    carousel.addEventListener("mouseleave", restart);
    carousel.addEventListener("focusin", () => window.clearInterval(timer));
    carousel.addEventListener("focusout", restart);
    render();
    restart();
  };

  setupCarousel({
    rootSelector: "[data-carousel]",
    trackSelector: ".client-track",
    slideSelector: "[data-carousel-slide]",
    dotsSelector: "[data-carousel-dots]",
    previousSelector: "[data-carousel-prev]",
    nextSelector: "[data-carousel-next]",
  });
  setupCarousel({
    rootSelector: "[data-remarks-carousel]",
    trackSelector: ".remarks-track",
    slideSelector: "[data-remark-slide]",
    dotsSelector: "[data-remarks-dots]",
    previousSelector: "[data-remarks-prev]",
    nextSelector: "[data-remarks-next]",
    multiSlide: false,
  });
})();
