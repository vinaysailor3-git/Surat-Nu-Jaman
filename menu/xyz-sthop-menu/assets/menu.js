
document.querySelectorAll('[data-language]').forEach(button => {
  button.addEventListener('click', () => {
    const language = button.dataset.language;
    document.documentElement.lang = language;
    document.querySelectorAll('[data-en]').forEach(element => {
      element.textContent = element.getAttribute('data-' + language) || element.dataset.en;
    });
    document.querySelectorAll('[data-language]').forEach(control => control.setAttribute('aria-pressed', String(control === button)));
  });
});
