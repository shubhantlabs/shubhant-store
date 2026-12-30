# Shubhant Store 🛒

Our e-commerce product — a full online store with categories, real product photos, search, cart, checkout and a connected admin dashboard.

- **Live store:** https://shubhantlabs.github.io/shop/
- **Admin dashboard:** https://shubhantlabs.github.io/shop/admin/

Built by **Shubhant Labs** — we build professional websites for businesses and brands. Want this store for your brand? [Talk to us](https://shubhantlabs.github.io/#contact)

## 📁 Project Structure

```
index.html          ← page structure (HTML only)
css/style.css       ← design & colours
js/main.js          ← features & logic
js/products.js      ← data you edit (products / menu / courses)
images/             ← all photos, named by product
admin/              ← admin dashboard (own index.html, css/, js/)
README.md           ← this file
```

Code is formatted and commented so anyone can read and edit it.


## 🐍 Python Backend

Same human-readable structure in every Shubhant Labs project:

```
app/
├── models/       # One file per table
├── controllers/  # One file per resource
├── routes/       # web.py (pages) + api.py (JSON API)
└── services/
database/
├── schema.sql
└── seeders/
resources/views/
public assets: css/ js/ images/ admin/
run.py            # python run.py
requirements.txt
tests/
```

Run: `pip install -r requirements.txt` then `python run.py`
