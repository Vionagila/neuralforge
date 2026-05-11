document.addEventListener('DOMContentLoaded', () => {
    console.log('⚡ NeuralForge Dashboard loaded');
    animateValues();
});

function animateValues() {
    document.querySelectorAll('.hero-value').forEach(el => {
        const text = el.textContent;
        const hasB = text.includes('B');
        const hasK = text.includes(',');
        let target = parseFloat(text.replace(/,/g, ''));
        let current = 0;
        const duration = 1200;
        const step = target / (duration / 16);
        const animate = () => {
            current += step;
            if (current >= target) { el.textContent = text; return; }
            if (hasB) el.textContent = (current / 1000).toFixed(1) + 'B';
            else el.textContent = Math.round(current).toLocaleString();
            requestAnimationFrame(animate);
        };
        animate();
    });
}
