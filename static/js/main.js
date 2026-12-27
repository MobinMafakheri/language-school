// منوی موبایل
const menuToggle = document.getElementById('menuToggle');
const mainNav = document.getElementById('mainNav');

if (menuToggle && mainNav) {
    menuToggle.addEventListener('click', () => {
        mainNav.classList.toggle('open');
    });
}

// جابه‌جایی بین فرم ورود و ثبت‌نام
const authTabs = document.querySelectorAll('.auth-tab');
const authForms = document.querySelectorAll('.auth-form');

authTabs.forEach(tab => {
    tab.addEventListener('click', () => {
        const target = tab.dataset.target;

        authTabs.forEach(t => t.classList.remove('active'));
        authForms.forEach(f => f.classList.remove('active'));

        tab.classList.add('active');
        document.getElementById(target)?.classList.add('active');
    });
});

// نمایش/مخفی کردن رمز عبور
document.querySelectorAll('.password-toggle').forEach(btn => {
    btn.addEventListener('click', () => {
        const input = btn.closest('.password-field').querySelector('input');
        if (input.type === 'password') {
            input.type = 'text';
            btn.textContent = 'مخفی';
        } else {
            input.type = 'password';
            btn.textContent = 'نمایش';
        }
    });
});

// فیلتر ساده دوره‌ها (بدون وابستگی به فریم‌ورک)
// const filterBtns = document.querySelectorAll('.filter-btn');
// const courseCards = document.querySelectorAll('.course-card');

// filterBtns.forEach(btn => {
//     btn.addEventListener('click', () => {
//         const filter = btn.dataset.filter;

//         filterBtns.forEach(b => b.classList.remove('active'));
//         btn.classList.add('active');

//         courseCards.forEach(card => {
//             if (filter === 'all' || card.dataset.lang === filter || card.dataset.level === filter) {
//                 card.style.display = '';
//             } else {
//                 card.style.display = 'none';
//             }
//         });
//     });
// });