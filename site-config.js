// The temporary Cloudflare hostname changes if the tunnel is restarted.
window.SITE_CONFIG = {
  messengerPage: "",
  chatWebhookUrl: "https://disciplines-lip-camps-pocket.trycloudflare.com/webhook/7d444d15-61fc-4fe2-9cb7-fd534a012002/chat",
};

document.addEventListener("DOMContentLoaded", async () => {
  const link = document.getElementById("messenger-link");
  const page = window.SITE_CONFIG?.messengerPage?.trim();
  if (link && page) link.href = `https://m.me/${encodeURIComponent(page)}`;

  const webhookUrl = window.SITE_CONFIG?.chatWebhookUrl?.trim();
  if (webhookUrl) {
    const { createChat } = await import("https://cdn.jsdelivr.net/npm/@n8n/chat/dist/chat.bundle.es.js");
    createChat({
      webhookUrl,
      mode: "window",
      showWelcomeScreen: false,
      initialMessages: ["Kumusta! Magtanong tungkol sa Red Hat documentation na naka-index sa chatbot."],
      i18n: {
        en: {
          title: "Red Hat Docs AI",
          subtitle: "Answers grounded in indexed Red Hat documentation",
          inputPlaceholder: "I-type ang tanong mo...",
          getStarted: "Bagong usapan",
        },
      },
    });
  }
});
