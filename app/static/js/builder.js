const list = document.querySelector("#section-list");
const addButton = document.querySelector("#add-section");

function createSectionRow() {
  const row = document.createElement("div");
  row.className = "section-row";
  row.draggable = true;
  row.innerHTML = `
    <span class="handle">::</span>
    <select name="section_type[]">
      <option value="heading">heading</option>
      <option value="paragraph" selected>paragraph</option>
      <option value="image">image</option>
      <option value="quote">quote</option>
    </select>
    <input name="section_content[]" placeholder="Section content or image URL">
    <button class="button danger small remove-section" type="button">Remove</button>
  `;
  return row;
}

if (addButton && list) {
  addButton.addEventListener("click", () => {
    list.appendChild(createSectionRow());
  });

  list.addEventListener("click", (event) => {
    if (event.target.classList.contains("remove-section")) {
      event.target.closest(".section-row").remove();
    }
  });

  let dragging = null;

  list.addEventListener("dragstart", (event) => {
    dragging = event.target.closest(".section-row");
  });

  list.addEventListener("dragover", (event) => {
    event.preventDefault();
    const row = event.target.closest(".section-row");

    if (!row || row === dragging) {
      return;
    }

    const box = row.getBoundingClientRect();
    const offset = event.clientY - box.top;

    if (offset > box.height / 2) {
      row.after(dragging);
    } else {
      row.before(dragging);
    }
  });
}
