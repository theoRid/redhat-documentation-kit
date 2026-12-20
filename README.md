# Red Hat Documentation Kit

A small, reusable starter project for writing Red Hat support responses and recording technical cases consistently. The public site includes a chat widget connected to the Red Hat Docs workflow in the local n8n Docker project.

## Contents

- index.html and styles.css: public website and layout.
- site-config.js: n8n chatbot webhook and optional Facebook Page username.
- templates/email-response.md: customer email template.
- templates/redhat-support-case.pdf: fillable one-page case form.
- generate_pdf.py: rebuilds the PDF template with ReportLab.

## Quick start

1. Copy templates/email-response.md into your mail client and replace every bracketed placeholder.
2. Open templates/redhat-support-case.pdf in a PDF reader that supports forms, then fill in the incident details.
3. Confirm product version, impact, reproduction steps, evidence, and the requested next action before sending.

These are working templates, not official Red Hat support forms. Remove secrets and sensitive customer data before sharing.

## Website and chatbot

The site is published with GitHub Pages from the main branch root:

- Website: https://theorid.github.io/redhat-documentation-kit/
- Repository: https://github.com/theoRid/redhat-documentation-kit

The page embeds n8n's @n8n/chat widget and calls the Chat Trigger in the Red Hat Docs - Ingest workflow. The Chat Trigger's allowed origin is restricted to https://theorid.github.io. A dedicated nginx proxy passes only the chat webhook path; the n8n editor and other webhook/form paths are not exposed through this tunnel.

The current webhook uses a temporary Cloudflare quick tunnel. Its address changes if its container is recreated, and the tunnel has no uptime guarantee. If it changes, update chatWebhookUrl in site-config.js and commit the update to GitHub. A stable address needs a named Cloudflare Tunnel and a domain.

## Messenger button

Set messengerPage in site-config.js to the Facebook Page username to point the Messenger link at that Page. The website chatbot is separate from Facebook Messenger.

## Rebuild the PDF

Run generate_pdf.py from this folder using the project's Python runtime. The script writes templates/redhat-support-case.pdf.
