# QuickPisa Education | Multi-page demo
A responsive, dependency-free website prototype using HTML, CSS and vanilla JavaScript.

**This is a local demonstration, not a live payment or production authentication system.** Every institution, fee and receipt is illustrative. Never enter real student records, financial information, banking credentials, Aadhaar, or a real password.

## MacBookలో ఎలా ఓపెన్ చేయాలి?
1. ZIP ఫైల్‌ను Download చేసి, Double-click చేసి Extract చేయండి.
2. VS Code → File → Open Folder → `QuickPisa_Education` folder ఎంచుకోండి. మీ పాత project మార్చాల్సిన అవసరం లేదు.
3. VS Codeలో Terminal → New Terminal ఓపెన్ చేసి క్రింది command run చేయండి:

   ```bash
   python3 -m http.server 8000 --bind 127.0.0.1
   ```
4. Chromeలో `http://localhost:8000` ఓపెన్ చేయండి.
5. Student Login → **Try sample account** లేదా Sign Upలో కల్పిత details ఇవ్వండి.
6. Course → Pay demo fee → Simulate payment → Receipt / My Payments చూడండి.
7. Server stop చేయడానికి terminalలో Control+C నొక్కండి.

Python 3 unavailable? Install Python 3, or use an already-installed local static web server (e.g. VS Code Live Server). Open its localhost address. If port 8000 is occupied, use 8001 instead. Opening HTML files directly with Finder may not share account data across pages; always use the same localhost address and port.

## Demo account
Click **Try sample account**, or after first use log in using:
- Email: `sample@example.test`
- Demo password: `DemoOnly123`

You can create separate fictitious accounts and sign in using either email or mobile. No network or external API calls are made by the website.

## Project files
| File | Function |
|---|---|
| index.html | Professional homepage |
| courses.html | All sample courses, search and sort |
| schools.html | School directory |
| colleges.html | College directory |
| institutes.html | Training institute directory |
| payments.html | Simulated education fee payment |
| signup.html | Local demo registration |
| login.html | Local demo login / sample account |
| student.html | Student profile and dashboard |
| my-payments.html | Local payment history |
| receipt.html | Printable fictional receipt |
| updates.html | Sample portal updates |
| admin.html | Add, edit, remove and reset sample listings |
| styles.css | Responsive shared design |
| app.js | Shared data, UI and local demo workflow |
| generate_pages.py | Optional helper to recreate shared HTML shell; not needed to run |
| TESTING.md | Verification and limitations |

## How it works
All data is stored in localStorage on the same localhost origin. Demo passwords are salted and hashed locally using Web Crypto for demonstration (not secure server authentication). Admin is an unprotected prototype. Clear demo data using Demo admin → Reset demo data; this affects only this prototype's local browser storage.

## Before production
Replace the browser-only data and login with a secure backend and database; implement approved authentication, access controls, audit logs, privacy controls and server-side transaction idempotency. Real fee collection requires a verified, authorized provider and institution agreements. This demo does not integrate or claim authorization for BBPS, AEPS, Cashfree, Equitas or any real payment network. No actual transaction, card data, UPI identifier or customer money is handled.

Do not deploy this demo as a real payments website.
