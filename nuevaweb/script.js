// Carrusel de actividades
let slideIndex = 1;
const slides = document.querySelectorAll('.carousel-slide');
const indicators = document.querySelectorAll('.indicator');
const track = document.getElementById('carouselTrack');
const menuToggle = document.getElementById('menuToggle');
const nav = document.getElementById('nav');

// Mostrar slide inicial
showSlide(slideIndex);

// Función para mostrar slide específico
function showSlide(index) {
    if (slides.length === 0) return;
    if (index > slides.length) { slideIndex = 1; }
    if (index < 1) { slideIndex = slides.length; }
    const offset = -(slideIndex - 1) * 100;
    track.style.transform = 'translateX(' + offset + '%)';
    indicators.forEach(function(ind, i) {
        ind.classList.toggle('active', i === slideIndex - 1);
    });
}

function moveSlide(step) {
    slideIndex += step;
    showSlide(slideIndex);
}

function currentSlide(index) {
    slideIndex = index;
    showSlide(slideIndex);
}

let autoSlide = setInterval(function() {
    slideIndex++;
    showSlide(slideIndex);
}, 5000);

const carousel = document.querySelector('.carousel');
if (carousel) {
    carousel.addEventListener('mouseenter', function() { clearInterval(autoSlide); });
    carousel.addEventListener('mouseleave', function() {
        autoSlide = setInterval(function() {
            slideIndex++;
            showSlide(slideIndex);
        }, 5000);
    });
}

document.querySelectorAll('a[href^=\"#\"]').forEach(function(anchor) {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        var target = document.querySelector(this.getAttribute('href'));
        if (target) { target.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
        if (nav && nav.classList.contains('active')) {
            nav.classList.remove('active');
            menuToggle.classList.remove('active');
        }
    });
});

if (menuToggle) {
    menuToggle.addEventListener('click', function() {
        this.classList.toggle('active');
        nav.classList.toggle('active');
    });
}

window.addEventListener('resize', function() {
    if (window.innerWidth > 480 && nav && nav.classList.contains('active')) {
        nav.classList.remove('active');
        menuToggle.classList.remove('active');
    }
});
