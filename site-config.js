// Replace with the Facebook Page username when it is available.
// Example: { messengerPage: "your-page-username" }
window.SITE_CONFIG = { messengerPage: "" };
document.addEventListener("DOMContentLoaded", () => {
  const link = document.getElementById("messenger-link");
  const page = window.SITE_CONFIG?.messengerPage?.trim();
  if (link && page) link.href = `https://m.me/${encodeURIComponent(page)}`;
});
