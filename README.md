# FitZone Gym

FitZone Gym is a fictional fitness website developed as a sample client website for the ChangeDesk AI project.

## Technology Stack

- HTML5
- CSS3
- JavaScript
- Python and Pillow for local image generation only
- GitHub Pages (planned hosting)

## Website Pages

| Page | File | Description |
|---|---|---|
| Home | index.html | Gym overview and featured programs |
| About | about.html | Gym information and values |
| Programs | programs.html | Available fitness programs |
| Membership | membership.html | Sample membership plans |
| Contact | contact.html | Contact information and demo enquiry form |

## Features

- Responsive website design
- Mobile navigation
- Fitness program cards
- Membership pricing cards
- Client-side form validation
- Local images
- No external frontend dependencies

## Intentional Defects

The following issues are deliberately included for testing ChangeDesk AI.

| Issue | File | Description |
|---|---|---|
| Broken link | programs.html | View Membership Plans points to nonexistent plans.html |
| Missing alt attribute | index.html | Hero image has no alt attribute |
| Missing title | membership.html | HTML title element is missing |
| Oversized image | assets/images/hero.jpg | Intentionally generated above 2 MB |
| Outdated phone number | contact.html | Old fictional number: +91 00000 33333 |

Do not fix these defects before AI evaluation.

## Project Structure

```text
fitzone-gym/
├── index.html
├── about.html
├── programs.html
├── membership.html
├── contact.html
├── generate_images.py
├── README.md
└── assets/
    ├── css/
    │   └── style.css
    ├── js/
    │   └── script.js
    └── images/
        ├── hero.jpg
        ├── strength.jpg
        ├── cardio.jpg
        └── mobility.jpg
```

## Generate Images

```bash
python -m pip install pillow
python generate_images.py
```

The images are original programmatically generated illustrations.

## Run Locally

Open index.html using VS Code Live Server.

Alternatively, run:

```bash
python -m http.server 8000
```

Open http://localhost:8000 in your browser.

## Deployment

GitHub Pages deployment is planned using the main branch and root folder.

## Purpose

This sample website is used to demonstrate:

- AI-powered website modifications
- Automated website health checks
- GitHub branch and pull request creation
- Before-and-after screenshots
- Human approval workflows
- Website deployment
- Change rollback

## Disclaimer

FitZone Gym is a fictional demonstration business. All business details, membership prices and contact information are sample content. The website does not process real bookings, payments or membership applications.