/* Rilegge il frammento italiano modificabile e conserva la pagina incorporata se non è disponibile. */
const editablePage = document.querySelector('main[data-editable-content]');

if (editablePage) {
  fetch(editablePage.dataset.editableContent, { cache: 'no-cache' })
    .then((response) => response.ok ? response.text() : null)
    .then((content) => {
      if (!content) return;
      const updatedPage = new DOMParser().parseFromString(content, 'text/html').querySelector('main');
      if (!updatedPage || !updatedPage.querySelector('h1')) return;

      // Se la persona ha già iniziato a navigare, conserva il focus e la posizione correnti.
      if (editablePage.contains(document.activeElement) || location.hash) return;
      editablePage.replaceWith(updatedPage);
    })
    .catch(() => {});
}
