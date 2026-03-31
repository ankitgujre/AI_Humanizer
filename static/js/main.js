document.addEventListener('DOMContentLoaded', () => {
    
    // Toast initialization
    const toastElList = document.querySelectorAll('.toast')
    const toastList = [...toastElList].map(toastEl => new bootstrap.Toast(toastEl))
    
    // Theme toggle Logic
    const themeBtn = document.getElementById('theme-toggle');
    const htmlEl = document.documentElement;
    const iconEl = themeBtn ? themeBtn.querySelector('i') : null;

    // Load saved theme
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme) {
        setTheme(savedTheme);
    }

    if (themeBtn) {
        themeBtn.addEventListener('click', () => {
            const currentTheme = htmlEl.getAttribute('data-bs-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            setTheme(newTheme);
        });
    }

    function setTheme(theme) {
        htmlEl.setAttribute('data-bs-theme', theme);
        localStorage.setItem('theme', theme);
        if (iconEl) {
            if (theme === 'dark') {
                iconEl.className = 'bi bi-sun';
            } else {
                iconEl.className = 'bi bi-moon-stars';
            }
        }
    }

    // Copy to clipboard functionality
    const copyBtns = document.querySelectorAll('.copy-btn');
    copyBtns.forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const textToCopy = this.getAttribute('data-clipboard-text') || document.getElementById(this.getAttribute('data-target')).innerText;
            navigator.clipboard.writeText(textToCopy).then(() => {
                const originalText = this.innerHTML;
                this.innerHTML = '<i class="bi bi-check2"></i> Copied!';
                this.classList.replace('btn-outline-secondary', 'btn-success');
                setTimeout(() => {
                    this.innerHTML = originalText;
                    this.classList.replace('btn-success', 'btn-outline-secondary');
                }, 2000);
            });
        });
    });

    // Download Text functionality
    const downloadTxtBtn = document.getElementById('download-txt');
    if (downloadTxtBtn) {
        downloadTxtBtn.addEventListener('click', function(e) {
            e.preventDefault();
            const text = document.getElementById(this.getAttribute('data-target')).innerText;
            const blob = new Blob([text], { type: 'text/plain;charset=utf-8' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'humanized_text.txt';
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);
        });
    }

    // Word/Char count logic
    const textArea = document.getElementById('original_text');
    const wordCountEl = document.getElementById('word-count');
    const charCountEl = document.getElementById('char-count');
    
    if (textArea && wordCountEl && charCountEl) {
        textArea.addEventListener('input', updateCounts);
        // Initial count when loaded
        updateCounts();

        function updateCounts() {
            const text = textArea.value.trim();
            const chars = text.length;
            const words = text === '' ? 0 : text.split(/\s+/).length;
            
            charCountEl.innerText = chars;
            wordCountEl.innerText = words;
        }
    }

    // Loading overlay logic on form submission
    const humanizerForm = document.getElementById('humanizer-form');
    if (humanizerForm) {
        humanizerForm.addEventListener('submit', function() {
            const submitBtn = document.getElementById('submit-btn');
            if (submitBtn) {
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Humanizing...';
                setTimeout(() => { submitBtn.disabled = true; }, 0);
            }
        });
    }
});
