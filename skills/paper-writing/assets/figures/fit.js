// Makes the printed page as large as the figure; build_figures.py prints after this has run.
document.fonts.ready.then(() => {
  const box = document.body.getBoundingClientRect(), style = document.createElement("style");
  style.textContent = `@page { size: ${box.width * 0.75}pt ${Math.ceil(box.height * 0.75) + 0.75}pt; margin: 0 }`;
  document.head.append(style);
});
