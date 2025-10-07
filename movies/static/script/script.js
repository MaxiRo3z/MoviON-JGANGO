function App() {}

window.addEventListener('DOMContentLoaded', () => {
    window.app = new App();

    // Inicializar todos los carruseles
    const carrouselLists = document.querySelectorAll('.carrousel_list');

    carrouselLists.forEach(list => {
        const track = list.querySelector('.carrusel-track');
        if (!track) return;

        const items = track.querySelectorAll('.carrusel');
        if (!items.length) return;

        list.track = track;
        list.items = items;
        list.currentIndex = 0;

        const prevBtn = list.querySelector('.carrusel-prev');
        const nextBtn = list.querySelector('.carrusel-next');

        if (prevBtn) prevBtn.addEventListener('click', () => app.moveCarrousel(list, 'prev'));
        if (nextBtn) nextBtn.addEventListener('click', () => app.moveCarrousel(list, 'next'));
    });

    // Manejo del menú Películas
    const peliculasLink = document.querySelector('.nav_list li:nth-child(1)');
    if (peliculasLink) {
        peliculasLink.addEventListener('mouseenter', () => peliculasLink.classList.add('active'));
        peliculasLink.addEventListener('mouseleave', () => peliculasLink.classList.remove('active'));
    }

    // Botón de búsqueda
    const iconButton = document.querySelector('.icon_button img');
    const searchForm = document.querySelector('.search_form');
    if (iconButton && searchForm) {
        iconButton.addEventListener('click', () => searchForm.classList.toggle('active'));
    }
});

// Función para mover un carrusel
App.prototype.moveCarrousel = function(list, direction) {
    const items = list.items;
    const track = list.track;
    const listWidth = list.offsetWidth;

    if (!items.length) return;

    const itemStyle = getComputedStyle(items[0]);
    const itemWidth = items[0].offsetWidth + parseInt(itemStyle.marginRight);

    const visibleCount = Math.floor(listWidth / itemWidth);

    if (direction === 'prev') {
        list.currentIndex = Math.max(list.currentIndex - visibleCount, 0);
    } else if (direction === 'next') {
        list.currentIndex = Math.min(list.currentIndex + visibleCount, items.length - visibleCount);
    }

    const translateX = -(list.currentIndex * itemWidth);
    track.style.transform = `translateX(${translateX}px)`;
    track.style.transition = 'transform 0.5s ease';
};

// Función para mostrar trailer
function mostrarTrailer(trailerUrl) {
    const trailerContainer = document.getElementById("trailer-container");
    const trailerIframe = document.getElementById("trailer-iframe");
    if (trailerContainer && trailerIframe && trailerUrl) {
        trailerIframe.src = trailerUrl;
        trailerContainer.style.display = "block";
    }
}

// Función para togglear FAQ
function toggleFAQ(faqItem) {
    if (faqItem) faqItem.classList.toggle("active");
}
