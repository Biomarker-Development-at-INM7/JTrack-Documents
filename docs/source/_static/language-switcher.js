// Keep the reader's current section and search query when changing language.
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("a[data-doc-language]").forEach(link => {
    const update = () => {
      const target = new URL(link.href, window.location.href);
      target.search = window.location.search;
      target.hash = window.location.hash;
      link.href = target.href;
    };
    update();
    link.addEventListener("click", update);
    window.addEventListener("hashchange", update);
  });
});
