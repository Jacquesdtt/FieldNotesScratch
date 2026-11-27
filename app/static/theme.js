"use strict";

(() => {
  const root = document.documentElement;
  const preferenceKey = "fieldnotes:theme";

  function readTheme() {
    try {
      return localStorage.getItem(preferenceKey);
    } catch {
      return null;
    }
  }

  function applyTheme(theme) {
    root.dataset.theme = theme === "light" ? "light" : "dark";
  }

  // Apply the saved theme before the page styles are loaded.
  applyTheme(readTheme());

  document.addEventListener("DOMContentLoaded", () => {
    const toggle = document.querySelector("[data-theme-toggle]");
    const label = toggle.querySelector("[data-theme-label]");

    function updateToggle() {
      const next = root.dataset.theme === "light" ? "Dark" : "Light";
      const action = `Switch to ${next.toLowerCase()} mode`;
      label.textContent = next;
      toggle.setAttribute("aria-label", action);
      toggle.title = action;
    }

    function syncTheme() {
      applyTheme(readTheme());
      updateToggle();
    }

    updateToggle();
    toggle.hidden = false;
    toggle.addEventListener("click", () => {
      applyTheme(root.dataset.theme === "light" ? "dark" : "light");
      updateToggle();
      try {
        localStorage.setItem(preferenceKey, root.dataset.theme);
      } catch {
        // The current page still uses the selected theme when storage is unavailable.
      }
    });
    window.addEventListener("storage", event => {
      if (event.key === preferenceKey || event.key === null) syncTheme();
    });
    window.addEventListener("pageshow", event => {
      if (event.persisted) syncTheme();
    });
  });
})();
