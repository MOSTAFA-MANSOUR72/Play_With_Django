document.addEventListener('DOMContentLoaded', function () {
  const dropdown = document.getElementById('tagsDropdown');
  if (!dropdown) return;
  const toggle = dropdown.querySelector('.tags-dropdown-toggle');
  const menu = dropdown.querySelector('.tags-dropdown-menu');
  const checkboxes = menu ? menu.querySelectorAll('input[type="checkbox"]') : [];

  function updateToggleLabel() {
    const checked = menu.querySelectorAll('input[type="checkbox"]:checked');
    const count = checked.length;
    const total = checkboxes.length;
    if (count === 0) {
      toggle.innerHTML = 'Select tags &#9662;';
    } else if (count === total) {
      toggle.innerHTML = 'All tags selected &#9662;';
    } else {
      toggle.innerHTML = count + ' tag' + (count > 1 ? 's' : '') + ' selected &#9662;';
    }
  }

  function closeMenu(e) {
    if (!dropdown.contains(e.target)) {
      dropdown.classList.remove('show');
      toggle.setAttribute('aria-expanded', 'false');
    }
  }

  toggle.addEventListener('click', function (e) {
    e.preventDefault();
    e.stopPropagation();
    const isOpen = dropdown.classList.toggle('show');
    toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
  });

  checkboxes.forEach(function (cb) {
    cb.addEventListener('change', updateToggleLabel);
  });

  // Close the menu when clicking outside
  document.addEventListener('click', closeMenu);

  // Close on ESC
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      dropdown.classList.remove('show');
      toggle.setAttribute('aria-expanded', 'false');
    }
  });

  // Set initial label
  updateToggleLabel();
});
