document.addEventListener('DOMContentLoaded', () => {
  const description = document.querySelector('#description');
  const counter = document.querySelector('#char-count');

  if (description && counter) {
    const updateCount = () => {
      counter.textContent = `${description.value.length} / 5000`;
    };
    description.addEventListener('input', updateCount);
    updateCount();
  }

  const noteForm = document.querySelector('#note-form');
  if (noteForm) {
    noteForm.addEventListener('submit', (event) => {
      const fields = [...noteForm.querySelectorAll('[required]')];
      const hasBlankField = fields.some((field) => !field.value.trim());
      if (hasBlankField) {
        event.preventDefault();
        fields.find((field) => !field.value.trim())?.focus();
        fields.forEach((field) => {
          field.setCustomValidity(field.value.trim() ? '' : 'Please fill in this field.');
        });
        noteForm.reportValidity();
      }
    });
    noteForm.querySelectorAll('[required]').forEach((field) => {
      field.addEventListener('input', () => field.setCustomValidity(''));
    });
  }

  document.querySelectorAll('[data-confirm-delete]').forEach((button) => {
    button.closest('form')?.addEventListener('submit', (event) => {
      if (!window.confirm('Delete this note? This action cannot be undone.')) {
        event.preventDefault();
      }
    });
  });
});
