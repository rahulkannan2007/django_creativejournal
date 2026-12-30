
document.addEventListener("DOMContentLoaded", function () {

    // Smooth reveal animation
    const cards = document.querySelectorAll(
        ".feature-card, .game-card, .about-card"
    );

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.15
    });

    cards.forEach(card => {
        card.classList.add("reveal");
        observer.observe(card);
    });

});
