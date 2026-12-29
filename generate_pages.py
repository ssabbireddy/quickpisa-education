from pathlib import Path
pages = {
'index': ('Home','home'),
'courses': ('Courses','catalog'),
'colleges': ('Colleges','catalog'),
'schools': ('Schools','catalog'),
'institutes': ('Institutes','catalog'),
'payments': ('Pay fees','payments'),
'my-payments': ('Payment history','history'),
'signup': ('Create an account','signup'),
'login': ('Student login','login'),
'student': ('Student dashboard','student'),
'admin': ('Demo admin','admin'),
'updates': ('Latest updates','updates'),
'receipt': ('Demo receipt','receipt'),
}
nav=[('index','Home'),('courses','Courses'),('schools','Schools'),('colleges','Colleges'),('institutes','Institutes'),('payments','Pay fees')]
for key,(title,kind) in pages.items():
    links=''.join(f'<a href="{p}.html" {"aria-current=page" if key==p else ""}>{n}</a>' for p,n in nav)
    Path(f'{key}.html').write_text(f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | QuickPisa Education</title><link rel="stylesheet" href="styles.css"><script defer src="app.js"></script></head>
<body data-page="{key}" data-kind="{kind}">
<a class="skip" href="#main">Skip to content</a>
<div class="demo-banner"><span class="dot"></span> DEMO ENVIRONMENT • No real payments or student information</div>
<header><div class="nav-shell"><a class="brand" href="index.html" aria-label="QuickPisa Education home"><span class="brand-mark">Q<span>↗</span></span><span>Quick<span class="brand-accent">Pisa</span><small>EDUCATION</small></span></a><button class="menu-toggle" aria-expanded="false" aria-label="Open menu">☰</button><nav id="nav" aria-label="Main navigation">{links}</nav><div id="account" class="account"><a class="btn small outline" href="login.html">Log in</a><a class="btn small" href="signup.html">Sign up</a></div></div></header>
<main id="main" class="container" tabindex="-1"><noscript>Enable JavaScript to use this demo.</noscript></main>
<footer><div class="footer-inner"><div><strong>QuickPisa Education</strong><p>Explore. Learn. Pay smarter.</p></div><div><a href="my-payments.html">Payment history</a> <a href="updates.html">Updates</a> <a href="admin.html">Demo admin</a></div><span>Prototype only · All institutions, fees and receipts are fictional.</span></div></footer>
</body></html>''',encoding='utf-8')
