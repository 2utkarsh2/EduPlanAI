document.addEventListener("submit", (event) => {
  const editor = event.target.querySelector(".json-editor");
  if (!editor) return;
  try {
    JSON.parse(editor.value);
  } catch (error) {
    event.preventDefault();
    alert(`Invalid JSON: ${error.message}`);
  }
});
