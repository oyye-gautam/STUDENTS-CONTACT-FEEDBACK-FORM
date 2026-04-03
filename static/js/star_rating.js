// ─── Interactive Star Rating ───────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.star-rating-group').forEach(group => {
        const labels = Array.from(group.querySelectorAll('.star-label')).reverse();
        const icons  = labels.map(l => l.querySelector('.star-icon'));

        const highlight = (n) => icons.forEach((ic, i) => {
            ic.style.color = i <= n ? '#f8961e' : 'rgba(255,255,255,0.2)';
        });

        const restore = () => {
            const checked = group.querySelector('.star-radio:checked');
            const val = checked ? parseInt(checked.value) - 1 : -1;
            highlight(val);
        };

        labels.forEach((label, idx) => {
            label.addEventListener('mouseenter', () => highlight(idx));
            label.addEventListener('mouseleave', restore);
            label.querySelector('.star-radio').addEventListener('change', restore);
        });

        restore(); // Set initial state
    });
});
