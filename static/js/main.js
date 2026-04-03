// ─── Main JS ──────────────────────────────────────────────────────────────────

// Auto-dismiss flash alerts after 5s
document.addEventListener('DOMContentLoaded', () => {
    setTimeout(() => {
        document.querySelectorAll('.flash-alert').forEach(el => {
            el.classList.add('animate__fadeOutRight');
            setTimeout(() => el.remove(), 400);
        });
    }, 5000);

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(a => {
        a.addEventListener('click', e => {
            const target = document.querySelector(a.getAttribute('href'));
            if (target) { e.preventDefault(); target.scrollIntoView({ behavior: 'smooth' }); }
        });
    });

    // Animate numbers in hero stats
    document.querySelectorAll('.stat-number').forEach(el => {
        const target = parseInt(el.textContent);
        if (!isNaN(target)) animateNumber(el, target);
    });

    // Navbar active highlight on scroll
    const navbar = document.querySelector('.navbar-glass');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) navbar?.classList.add('scrolled');
        else navbar?.classList.remove('scrolled');
    });
});

function animateNumber(el, target) {
    let current = 0;
    const step = Math.ceil(target / 40);
    const timer = setInterval(() => {
        current = Math.min(current + step, target);
        el.textContent = current + (el.textContent.includes('%') ? '%' : '');
        if (current >= target) clearInterval(timer);
    }, 30);
}
