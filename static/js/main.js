const root = document.documentElement;
const savedTheme = localStorage.getItem("portfolio-theme");

if (savedTheme) {
  root.dataset.theme = savedTheme;
} else if (window.matchMedia("(prefers-color-scheme: light)").matches) {
  root.dataset.theme = "light";
}

function syncThemeIcon() {
  const icon = document.querySelector("[data-theme-toggle] i");
  if (!icon) return;
  icon.className = root.dataset.theme === "light" ? "fa-solid fa-sun" : "fa-solid fa-moon";
}

document.addEventListener("DOMContentLoaded", () => {
  syncThemeIcon();

  document.querySelector("[data-theme-toggle]")?.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "light" ? "dark" : "light";
    localStorage.setItem("portfolio-theme", root.dataset.theme);
    syncThemeIcon();
  });

  if (window.AOS) {
    AOS.init({ once: true, duration: 700, easing: "ease-out-cubic" });
  }

  if (window.gsap) {
    gsap.from(".app-nav", { y: -24, opacity: 0, duration: 0.7, ease: "power2.out" });
    gsap.from(".hero-actions .btn", { y: 16, opacity: 0, duration: 0.5, stagger: 0.08, delay: 0.35 });
  }

  initTyping();
  initGithubRepos();
  registerServiceWorker();
  requestNotificationPermission();
});

function initTyping() {
  const target = document.querySelector("[data-typing]");
  if (!target) return;
  const words = JSON.parse(target.dataset.typing);
  let wordIndex = 0;
  let charIndex = 0;
  let deleting = false;

  const tick = () => {
    const word = words[wordIndex];
    target.textContent = word.slice(0, charIndex);
    if (!deleting && charIndex < word.length) charIndex += 1;
    else if (deleting && charIndex > 0) charIndex -= 1;
    else {
      deleting = !deleting;
      if (!deleting) wordIndex = (wordIndex + 1) % words.length;
    }
    setTimeout(tick, deleting ? 45 : 90);
  };
  tick();
}

async function initGithubRepos() {
  const container = document.querySelector("[data-github-repos]");
  if (!container) return;
  container.innerHTML = '<div class="surface-card repo-tile">Loading GitHub repositories...</div>';
  try {
    const response = await fetch("/api/github/");
    const data = await response.json();
    const repos = Array.isArray(data.repositories) ? data.repositories : [];
    container.innerHTML = repos.slice(0, 4).map((repo) => `
      <a class="surface-card repo-tile" href="${repo.html_url}" target="_blank" rel="noopener">
        <strong><i class="fa-brands fa-github"></i> ${repo.name}</strong>
        <p class="muted small mb-2">${repo.description || "Repository from GitHub profile"}</p>
        <span class="small"><i class="fa-regular fa-star"></i> ${repo.stargazers_count} &nbsp; <i class="fa-solid fa-code-branch"></i> ${repo.forks_count}</span>
      </a>
    `).join("");
  } catch (error) {
    container.innerHTML = '<div class="surface-card repo-tile">GitHub repositories are unavailable right now.</div>';
  }
}

// function registerServiceWorker() {
//   if ("serviceWorker" in navigator) {
//     navigator.serviceWorker.register("/static/js/service-worker.js").catch(() => {});
//   }
// }

function requestNotificationPermission() {
  if (!("Notification" in window)) return;
  const asked = localStorage.getItem("portfolio-notification-asked");
  if (!asked && Notification.permission === "default") {
    localStorage.setItem("portfolio-notification-asked", "true");
  }
}
