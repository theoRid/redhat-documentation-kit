# Red Hat Documentation Kit

A small, reusable starter project for writing Red Hat support responses and recording technical cases consistently.

## Contents

- `index.html` and `styles.css` - responsive public landing page for the kit.
- `site-config.js` - optional Facebook Page username for the Messenger button.
- `templates/email-response.md` - customer-facing email with editable placeholders and a clear next-step structure.
- `templates/redhat-support-case.pdf` - fillable one-page PDF for capturing issue details before escalation or handoff.
- `generate_pdf.py` - rebuilds the PDF template using the bundled Python runtime and ReportLab.

## Quick start

1. Copy `templates/email-response.md` into your mail client and replace every bracketed placeholder.
2. Open `templates/redhat-support-case.pdf` in a PDF reader that supports forms, then fill in the incident details.
3. Confirm product version, impact, reproduction steps, evidence, and the requested next action before sending.

The templates are generic and are not official Red Hat support forms. Use only information approved for sharing, and remove secrets, credentials, and sensitive customer data from logs before attaching them.

## Publish the website for free

The site is static and can be deployed as a free Render Static Site:

1. Put this folder in a GitHub repository and push the files.
2. In Render, choose **New > Static Site**, connect the repository, and select the branch.
3. Set the publish directory to `.` and deploy. No build command is needed.

Render provides a public `onrender.com` address. Free hosting has usage limits; see [Render's free deployment details](https://render.com/docs/free).

## Set up the Messenger button

The website button opens the Facebook Page's Messenger conversation. Edit `site-config.js` and set `messengerPage` to the Page username, for example `your-page-username`. The final link will be `https://m.me/your-page-username`.

This is a click-to-chat link, not an automated chatbot. A chatbot needs a Meta developer app, a connected Facebook Page, a public HTTPS webhook, and the required permissions. Meta's [Messenger quick start](https://developers.facebook.com/docs/messenger-platform/getting-started/quick-start) describes that setup. Until you provide the Page username, the button opens Messenger generally.

## Rebuild the PDF

From this folder, run:

```powershell
& 'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe' .\generate_pdf.py
```

The script writes `templates/redhat-support-case.pdf`.
